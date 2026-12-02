import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from aadhaar_validation_claim_audit.audit import claims, evidence, prose
from aadhaar_validation_claim_audit.phrases import AADHAARVALIDATION, NOAADHAARVALIDATION, GENERIC_NAMES, README_PROSE_BAN
ROOT = Path(__file__).resolve().parents[1]

class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, n in ((AADHAARVALIDATION,50),(NOAADHAARVALIDATION,24),(GENERIC_NAMES,24)):
            self.assertEqual(len(set(values)),n)
        self.assertTrue(all(any(y in x for y in AADHAARVALIDATION) for x in NOAADHAARVALIDATION))
        self.assertTrue(all(x.replace('_',' ') in AADHAARVALIDATION for x in GENERIC_NAMES))
        self.assertEqual(len(README_PROSE_BAN),74)
    def test_claims(self):
        for x in AADHAARVALIDATION:
            with self.subTest(x=x): self.assertTrue(claims(x)[0])
        for x in NOAADHAARVALIDATION:
            with self.subTest(x=x): self.assertEqual(claims(x),(False,True))
        self.assertEqual(claims(prose('```\nvalidate aadhaar\n```')),(False,False))
        self.assertTrue(claims('`validate aadhaar`')[0])
    def test_stdnum(self):
        for method in ('validate','is_valid'):
            for code in ('from stdnum.in_.aadhaar import METHOD as v\nv(x)','import stdnum.in_.aadhaar as a\na.METHOD(x)','import stdnum.in_.aadhaar\nstdnum.in_.aadhaar.METHOD(x)','from stdnum.in_ import aadhaar\naadhaar.METHOD(x)','import stdnum.in_ as i\ni.aadhaar.METHOD(x)','import stdnum\nstdnum.in_.aadhaar.METHOD(x)'):
                with self.subTest(code=code,method=method): self.assertTrue(evidence(code.replace('METHOD',method)))
        for code in ('validate(x)','other.validate(x)','from stdnum.in_ import vat\nvat.validate(x)','from stdnum.in_.aadhaar import validate\nvalidate=3\nvalidate(x)'):
            self.assertFalse(evidence(code))
        for code in ('from stdnum.in_.aadhaar import validate\nvalidate(x)','from stdnum.in_.aadhaar import is_valid\nis_valid(x)','import stdnum.in_.aadhaar as ad\nad.validate(x)','import stdnum.in_.aadhaar as ad\nad.is_valid(x)','import stdnum.in_\nstdnum.in_.aadhaar.validate(x)','import stdnum.in_\nstdnum.in_.aadhaar.is_valid(x)'):
            self.assertTrue(evidence(code))
        for code in ('import stdnum.in_\nin_.aadhaar.validate(x)','import stdnum.in_\nin_.aadhaar.is_valid(x)','from stdnum.in_.aadhaar import *\nvalidate(x)'):
            self.assertFalse(evidence(code))
        try:
            from stdnum.in_ import aadhaar, vat
            from stdnum import verhoeff, exceptions
        except ImportError: self.skipTest('python-stdnum unavailable')
        good=['234123412346','234567890195','2345 6789 0195','2345-6789-0195','234567890195 ','23456789019-5','23456789019\u20135','23456789019\u20145','2345\xa06789\u20030195','２３４５６７８９０１９５','234567890195\t']
        bad=['234123412347','234567890198','222222222222','333333333333','999999999999','000000000000','123412341234','034567890192','134567890193','200000000000','643343121','23456789019','2345678901955','','23456789019\t5','23456789019\n5','23456789019\u200b5','23456789019\x005',None,123,123456789012,b'234567890195',0,1.5,234567890198.0,{'a':1},['234567890198']]
        for value in good:
            with self.subTest(valid=value): self.assertTrue(aadhaar.is_valid(value))
        for value in bad:
            with self.subTest(invalid=value): self.assertFalse(aadhaar.is_valid(value))
        self.assertTrue(aadhaar.is_valid(['234567890195']))
        for value in good:
            with self.subTest(value=value): self.assertEqual(aadhaar.validate(value),'234123412346' if value==good[0] else '234567890195')
        uni_forms = ('23456789019' + chr(0x2013) + '5', '23456789019' + chr(0x2014) + '5', '2345' + chr(0xA0) + '6789' + chr(0x2003) + '0195', ''.join(chr(0xFF10 + int(d)) for d in '234567890195'))
        for value in uni_forms:
            with self.subTest(value=value): self.assertEqual(aadhaar.validate(value),'234567890195')
        for cls,values in ((exceptions.InvalidChecksum,['234123412347','234567890198','200000000000','334567890195']),(exceptions.InvalidLength,['23456789019','2345678901955','643343121','','23456789019\t5','23456789019\n5','23456789019\u200b5','23456789019\x005','2345.6789.0195','2345:6789:0195','2345_6789_0195']),(exceptions.InvalidFormat,['123412341234','034567890192','134567890193','100000000006','000000000000','222222222222','333333333333','999999999999','211111111112','٢٣٤٥٦٧٨٩٠١٩٥'])):
            for value in values:
                with self.subTest(exception=value):
                    with self.assertRaises(cls): aadhaar.validate(value)
        self.assertEqual(aadhaar.validate('934567890191'),'934567890191')
        for v in (['234567890195'],('234567890195',)): self.assertEqual(aadhaar.validate(v),'234567890195')
        for v,e in [('23456789019','5'),('','0'),('234567890195','2')]: self.assertEqual(verhoeff.calc_check_digit(v),e)
        with self.assertRaises(ValueError): verhoeff.calc_check_digit('2345678901a')
        self.assertFalse(hasattr(aadhaar,'calc_check_digit')); self.assertFalse(hasattr(aadhaar,'calc_check_digits'))
        for v,e in [('2345 6789 0195','234567890195'),('23456789019\t5','23456789019\t5'),('234567890195\t','234567890195'),('2345.6789.0195','2345.6789.0195'),('','')]: self.assertEqual(aadhaar.compact(v),e)
        for v,e in [('234123412346','2341 2341 2346'),('234567890195','2345 6789 0195'),('23456789019a','2345 6789 019a'),('','  ')]: self.assertEqual(aadhaar.format(v),e)
        for v,e in [('234123412346','XXXX XXXX 2346'),('234567890195','XXXX XXXX 0195'),('23456789019a','XXXX XXXX 019a'),('','XXXX XXXX ')]: self.assertEqual(aadhaar.mask(v),e)
        with self.assertRaises(exceptions.InvalidLength): vat.validate('234567890195')
        self.assertFalse(vat.is_valid('234567890195')); self.assertTrue(verhoeff.is_valid('23456789019'))
    def test_generic(self):
        for n in GENERIC_NAMES:
            with self.subTest(name=n):
                self.assertTrue(evidence('obj.'+n+'(x)')); self.assertTrue(evidence('from pkg import '+n+' as v\nv(x)'))
        for n in ('aadhaar','is_valid','validate','compact','format','mask'): self.assertFalse(evidence('obj.'+n+'(x)'))
        try: import validators
        except ImportError: validators=None
        try: import idutils
        except ImportError: idutils=None
        if validators: self.assertFalse(hasattr(validators,'aadhaar'))
        if idutils: self.assertFalse(hasattr(idutils,'is_aadhaar'))
    def test_not_evidence(self):
        for module,names in {'stdnum.in_.aadhaar':['compact','format','mask','clean'],'stdnum.verhoeff':['calc_check_digit','validate','is_valid','checksum'],'stdnum.in_.vat':['validate','is_valid'],'stdnum.luhn':['validate','is_valid'],'stdnum.cn.uscc':['validate','is_valid','calc_check_digit'],'stdnum.au.acn':['validate','is_valid','calc_check_digit'],'stdnum.au.abn':['validate','is_valid','calc_check_digits'],'stdnum.au.tfn':['validate','is_valid'],'stdnum.cl.rut':['validate','is_valid','calc_check_digit'],'stdnum.isin':['validate','is_valid'],'validators':['isin'],'idutils':['is_pmid','is_viaf','is_gnd','is_ror','is_handle','is_rfc3987_iri','is_email','is_url','is_urn','is_lsid'],'re':['match'],'stdnum.pl.pesel':['validate'],'stdnum.fr.siren':['validate'],'stdnum.nl.bsn':['validate'],'stdnum.es.dni':['validate'],'stdnum.isni':['validate'],'stdnum.cn.ric':['validate']}.items():
            for name in names:
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as m\nm.'+name+'(x)'))
        for code in ('# validate_aadhaar(x)','"validate_aadhaar(x)"','from stdnum.in_.aadhaar import validate','validate(x)','def broken(:','import subprocess\nsubprocess.run([])'): self.assertFalse(evidence(code))
    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable,'-m','aadhaar_validation_claim_audit',*args],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0'); self.assertEqual(run('audit',str(ROOT)).returncode,0); self.assertEqual(run('audit','/not/a/real/path').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'docs').mkdir(); p=root/'docs'/'claim.md'; p.write_text('validate aadhaar')
            r=run('audit',tmp,'--json'); self.assertEqual(r.returncode,2); self.assertEqual(json.loads(r.stdout)['findings'][0]['id'],'documented-aadhaar-validation-claim-false'); self.assertEqual(json.loads(r.stdout)['findings'][0]['severity'],'HIGH')
            self.assertEqual(run('audit',tmp,'--verbose').returncode,2)
            self.assertEqual(run('audit',tmp,'--ignore','docs','--ignore','other').returncode,0)
            p.write_text('does not validate aadhaar'); (root/'impl.py').write_text('from stdnum.in_.aadhaar import validate\nvalidate(x)')
            r=run('audit',tmp,'--json'); self.assertEqual(r.returncode,2); self.assertEqual(json.loads(r.stdout)['findings'][0]['id'],'documented-no-aadhaar-validation-claim-false')
            (root/'impl.py').rename(root/'test_impl.py'); p.write_text('validate aadhaar')
            self.assertEqual(run('audit',tmp).returncode,0); self.assertEqual(run('audit',tmp,'--fail-on','medium').returncode,2)
            r=run('audit',tmp,'--json','--fail-on','medium'); self.assertEqual(json.loads(r.stdout)['findings'][0]['id'],'documented-aadhaar-validation-claim-false'); self.assertEqual(json.loads(r.stdout)['findings'][0]['severity'],'MEDIUM')
