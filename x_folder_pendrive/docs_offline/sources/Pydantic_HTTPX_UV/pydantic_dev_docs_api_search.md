# Reference: pydantic_dev_docs_api_search
> Source: https://pydantic.dev/docs/api/search?q=validation&goal=Understand+why+data+validation+failed | Category: Pydantic_HTTPX_UV

{
  "schema_version": "1",
  "query": "validation",
  "goal": "Understand why data validation failed",
  "filters": {
    "libraries": [
      "validation",
      "ai",
      "logfire"
    ]
  },
  "total": 6,
  "returned": 6,
  "results": [
    {
      "rank": 1,
      "title": "Instrument Pydantic: log and measure model validation: Verify it worked",
      "url": "https://pydantic.dev/docs/logfire/integrations/pydantic/#verify-it-worked",
      "excerpt": "Instrument Pydantic: log and measure model validation: Verify it worked\n\nVerify it worked Validate one of your models (for example, construct it from user input), then open the Live view for the individual validations, or the Metrics page for the validation counts. Within a few seconds you’ll see the validation appear.",
      "score": 1,
      "library": {
        "id": "logfire",
        "name": "Pydantic Logfire"
      },
      "sections": []
    },
    {
      "rank": 2,
      "title": "Validators: Field validators",
      "url": "https://pydantic.dev/docs/validation/latest/concepts/validators/#field-validators",
      "excerpt": "Canonical code symbols: pydantic.functional_validators.WrapValidator, WrapValidator, Wrap Validator, pydantic.functional_validators.wrapvalidator, wrapvalidator, pydantic.functional_validators.PlainValidator, PlainValidator, Plain Validator, pydantic.functional_validators.plainvalidator, plainvalidator, pydantic.functional_validators.BeforeValidator, BeforeValidator, Before Validator, pydantic.functional_validators.beforevalidator, beforevalidator, pydantic.functional_validators.AfterValidator, AfterValidator, After Validator, pydantic.functional_validators.aftervalidator, aftervalidator, pydantic.functional_validators.field_validator, field_validator, field validator, fieldvalidator, ensure_list, ensure list, ensurelist, False, false, check_fields, check fields, checkfields",
      "score": 1,
      "library": {
        "id": "validation",
        "name": "Pydantic"
      },
      "sections": []
    },
    {
      "rank": 3,
      "title": "Annotate an agent run: Record your judgment",
      "url": "https://pydantic.dev/docs/logfire/evaluate/annotate-agent-runs/#record-your-judgment",
      "excerpt": "Annotate an agent run: Record your judgment\n\nRecord your judgment Choose a verdict using the criterion your team agreed on, then add enough context for someone else to understand the decision: Pass: the run met the criterion you are reviewing. Neutral: the run is neither clearly good nor clearly bad, or does not have enough information for a pass or fail. Fail: the run did not meet the criterion you are reviewing. Use Comment to state the evidence you found in the run. Add Tags to group related reviews, such as hallucination, tone, or tool-error. Select Save to store the annotation and move to the next run. On the last run in the table, the button reads Save and close.Add a category and an expected outputTwo more fields appear once a verdict says something went wrong. Both are optional. Category appears for a Neutral or Fail verdict. Pick the failure mode from the list: hallucination, wrong tool, off topic, refused, format error, or slow. Using a consistent category is what lets you group failures later instead of reading every comment. Expected output appears for a Fail verdict, and stays visible once it has content. Write the answer the agent should have given. This is the field that turns a failing run into a reusable test case, so write it out in full rather than describing it.",
      "score": 0.983871,
      "library": {
        "id": "logfire",
        "name": "Pydantic Logfire"
      },
      "sections": []
    },
    {
      "rank": 4,
      "title": "Review AI outputs by hand: Make the judgment reusable",
      "url": "https://pydantic.dev/docs/logfire/evaluate/human-review/#make-the-judgment-reusable",
      "excerpt": "Review AI outputs by hand: Make the judgment reusable\n\nMake the judgment reusable Agree on one sentence that defines the criterion before reviewing. For example: “The answer resolves the customer’s question without inventing details.”For each run: Choose Pass, Neutral, or Fail using that criterion. Add a comment that identifies the evidence behind the verdict. Add tags such as hallucination, tone, or tool-error when they will help reviewers find related cases. Use the resulting annotations as calibration data for automated evaluators or as leads for new dataset cases. Adding a failing production interaction to a dataset lets future offline experiments check that behavior again.",
      "score": 0.968254,
      "library": {
        "id": "logfire",
        "name": "Pydantic Logfire"
      },
      "sections": []
    },
    {
      "rank": 5,
      "title": "Usage Errors: Unsupported type for validate_call",
      "url": "https://pydantic.dev/docs/validation/latest/errors/usage_errors/#validate-call-type",
      "excerpt": "Usage Errors: Unsupported type for validate_call\n\nUnsupported type for validate_call validate_call has some limitations on the callables it can validate. This error is raised when you try to use it with an unsupported callable. Currently the supported callables are functions (including lambdas, but not built-ins) and methods and instances of partial. In the case of partial, the function being partially applied must be one of the supported callables.@classmethod, @staticmethod, and @propertyThese decorators must be put before validate_call.from pydantic import PydanticUserError, validate_call # error try: class A: @validate_call @classmethod def f1(cls): ... except PydanticUserError as exc_info: assert exc_info.code == 'validate-call-type' # correct @classmethod @validate_call def f2(cls): ... ClassesWhile classes are callables themselves, validate_call can’t be applied on them, as it needs to know about which method to use (__init__ or __new__) to fetch type annotations. If you want to validate the constructor of a class, you should put validate_call on top of the appropriate method instead.from pydantic import PydanticUserError, validate_call # error try: @validate_call class A1: ... except PydanticUserError as exc_info: assert exc_info.code == 'validate-call-type' # correct class A2: @validate_call def __init__(self): ... @validate_call def __new__(cls): ... Callable instancesAlthough instances can be callable by implementing a __call__ method, currently the instances of these types cannot be validated with validate_call. This may change in the future, but for now, you should use validate_call explicitly on __call__ instead.from pydantic import PydanticUserError, validate_call # error try: class A1: def __call__(self): ... validate_call(A1()) except PydanticUserError as exc_info: assert exc_info.code == 'validate-call-type' # correct class A2: @validate_call def __call__(self): ... Invalid signatureThis is generally less common, but a possible reason is that you are trying to validate a method that doesn’t have at least one argument (usually self).from pydantic import PydanticUserError, validate_call try: class A: def f(): ... validate_call(A().f) except PydanticUserError as exc_info: assert exc_info.code == 'validate-call-type'\n\nCanonical code symbols: validate_call, validate call, validatecall, __init__, init, __new__, new, __call__, call",
      "score": 0.953125,
      "library": {
        "id": "validation",
        "name": "Pydantic"
      },
      "sections": []
    },
    {
      "rank": 6,
      "title": "pydantic_core.core_schema",
      "url": "https://pydantic.dev/docs/validation/latest/api/pydantic-core/pydantic_core_schema/",
      "excerpt": ": None The value must be at least this length strip_whitespace : bool | None Default: None Whether to strip whitespace from the value to_lower : bool | None Default: None Whether to convert the value to lowercase to_upper : bool | None Default: None Whether to convert the value to uppercase ascii_only : bool | None Default: None Whether the value must contain only ASCII characters regex_engine : Literal[‘rust-regex’, ‘python-re’] | None Default: None The regex engine to use for pattern validation. Default is ‘rust-regex’. rust-regex uses the regex Rust crate, which is non-backtracking and therefore more DDoS resistant, but does not support all regex features. python-re use the re module, which supports all regex features, but may be slower.",
      "score": 0.938462,
      "library": {
        "id": "validation",
        "name": "Pydantic"
      },
      "sections": []
    }
  ]
}
