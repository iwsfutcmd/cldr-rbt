//! Test-only adapter. Use the same XML and fixture runner as PyICU.
use icu_experimental::transliterate::{RuleCollection, Transliterator};
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;

#[pyclass(unsendable)]
struct Transform(Transliterator);

#[pymethods]
impl Transform {
    #[new]
    fn new(id: &str, rules: &str) -> PyResult<Self> {
        let locale = id
            .parse()
            .map_err(|_| PyValueError::new_err(format!("Invalid transform ID {id}")))?;
        let mut collection = RuleCollection::default();
        collection.register_source(&locale, rules, [], false, true);
        let provider = collection.as_provider();
        Transliterator::try_new_unstable(&provider, &provider, &provider, &locale)
            .map(Self)
            .map_err(|error| PyValueError::new_err(format!("{id} failed to compile ({error})")))
    }

    fn transliterate(&self, text: String) -> String {
        self.0.transliterate(text)
    }
}

#[pymodule]
fn rbt_icu4x(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Transform>()
}
