# -*- coding: utf-8 -*-
"""第2层 R06 分支 D 的 820 页主题与模块化内容数据。"""
import re, json, os, hashlib
from r06_d_data import MODULES, MOD_BY_CODE, INPLACE, TOOLS, TOOL_BY_SLUG, SRC, code_num

HERE = os.path.dirname(os.path.abspath(__file__))

def hval(code, salt="", lo=1, hi=100):
    return lo + code_num(code, salt, hi - lo + 1, 0)

# ---------------- D06 AI 辅助测试（R06 重点，220 页） ----------------
D06_NEW_CATS = [
    dict(key="unit", label="单元测试生成", aspect="隔离依赖、单输入单断言与失败定位", framework="pytest 8.x / GoogleTest 1.14 / Unity",
         cmds=["pytest -q --maxfail=1", "pytest --cov=src --cov-report=term-missing", "ctest --output-on-failure", "ceedling test:all"],
         targets=[("ring-buffer","环形缓冲区"),("crc16","CRC16 帧校验"),("varint","LEB128 变长整数"),("baud-divisor","UART 波特率分频"),("voltage-clamp","电压钳位函数"),("json-validator","设备上报校验器"),("retry-policy","重试策略"),("checksum8","8 位校验和"),("version-compare","版本号比较"),("fixed-point","定点缩放运算")],
         assertion="对每个正常、边界与非法输入分别断言返回值或异常类型",
         failure="只断言非空或把多个行为塞进一个用例，失败时无法定位分支"),
    dict(key="integration-e2e", label="集成与端到端测试生成", aspect="契约、外部服务替身与真实链路验证", framework="pytest + requests / Playwright / k6",
         cmds=["pytest -q -m integration", "npx playwright test --reporter=list", "k6 run --vus 10 --duration 30s load.js", "pytest -q --junitxml=reports/integration.xml"],
         targets=[("mqtt-publish","MQTT 发布订阅链路"),("http-api","HTTP 设备管理接口"),("uart-echo","UART 回显链路"),("modbus-rtu","Modbus RTU 主从通信"),("i2c-sensor","I2C 传感器读取"),("ble-gatt","BLE GATT 特征读写"),("ota-update","OTA 升级与回滚"),("spi-flash","SPI Flash 读写擦除"),("can-frame","CAN 帧收发"),("watchdog-reset","看门狗复位流程")],
         assertion="同时断言协议状态码、业务字段与可观察副作用",
         failure="只验证 200 状态码而不校验响应字段与服务端落库结果"),
    dict(key="spec", label="规格驱动测试设计", aspect="从需求条目到可执行断言与追踪矩阵", framework="Gherkin / OpenAPI / pytest-bdd",
         cmds=["pytest --collect-only -q", "pytest -q -k acceptance", "npx @cucumber/cucumber --dry-run", "pytest --junitxml=reports/spec.xml"],
         targets=[("requirements-trace","需求追踪"),("acceptance-gherkin","验收场景"),("api-contract","接口契约"),("register-map","寄存器映射"),("state-machine","协议状态机"),("cli-exit-codes","CLI 退出码"),("error-taxonomy","错误码分类"),("timing-budget","时序预算"),("power-rail","电源轨约束"),("ota-rollback","OTA 回滚条件")],
         assertion="每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应",
         failure="规格验收标准写着“正常工作”，测试无法判定通过或失败"),
    dict(key="boundary", label="边界值与等价类测试", aspect="闭区间端点、字节宽度与资源上限", framework="pytest.mark.parametrize / GoogleTest / Ceedling",
         cmds=["pytest -q -k boundary", "pytest --collect-only -q -k boundary", "ctest -R boundary --output-on-failure", "ceedling test:all"],
         targets=[("uint8-wrap","uint8 回绕"),("signed-min","有符号最小值"),("string-length","字符串长度"),("array-empty","空数组"),("mtu-size","MTU 尺寸"),("timeout-zero","零超时"),("baud-extreme","极限波特率"),("temp-range","温度范围"),("flash-boundary","Flash 分区边界"),("ring-capacity","环形缓冲区容量")],
         assertion="每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi",
         failure="只测区间中点，遗漏 lo/hi 端点与超长一字节输入"),
    dict(key="tdd", label="TDD 红绿重构工作流", aspect="先写失败测试、最小实现与重构防回归", framework="pytest / cargo test / JUnit 5",
         cmds=["pytest -q", "cargo test -- --nocapture", "mvn -q -Dtest=DeviceTest test", "git diff --stat"],
         targets=[("frame-parser","长度前缀分帧"),("state-machine","连接状态机"),("scheduler","任务调度器"),("pool-allocator","固定块分配器"),("frame-codec","帧编解码"),("lru-cache","LRU 缓存"),("retry-timer","重试定时器"),("config-validator","配置校验"),("log-formatter","日志格式化"),("gpio-driver","GPIO 驱动")],
         assertion="先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构",
         failure="先写实现再补测试，测试从未在缺陷版本上失败过"),
    dict(key="property", label="属性测试与不变量", aspect="随机生成、收缩反例与固定种子复现", framework="Hypothesis 6.x / fast-check / proptest",
         cmds=["pytest -q -k property", "pytest --hypothesis-show-statistics", "npx vitest run property", "cargo test property_"],
         targets=[("roundtrip-codec","编解码往返"),("checksum-detect","校验和检错"),("sort-stable","排序稳定性"),("clamp-bounds","钳位不变量"),("set-union","集合运算"),("parser-idempotent","解析幂等"),("length-conservation","长度守恒"),("monotonic-clock","单调时钟"),("state-reachable","状态可达性"),("no-aliasing","无别名副作用")],
         assertion="随机输入验证不变量，失败时保存最小反例与随机种子",
         failure="随机种子未固定且失败用例不可复现"),
    dict(key="mutation", label="变异测试与测试有效性", aspect="运算符/边界/返回值变异体与杀死率", framework="mutmut / Stryker / cargo-mutants",
         cmds=["mutmut run", "mutmut results", "npx stryker run", "cargo mutants --list"],
         targets=[("boundary-operator","比较运算符边界"),("boolean-negate","布尔条件取反"),("return-value","返回值替换"),("arithmetic-op","算术运算符"),("constant-zero","常量置零"),("condition-remove","条件分支删除"),("call-delete","关键调用删除"),("loop-bound","循环边界"),("assignment-swap","赋值目标互换"),("timeout-unit","超时单位变异")],
         assertion="变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除",
         failure="只追求行覆盖率，变异体存活却说测试充分"),
    dict(key="coverage", label="覆盖率与盲区治理", aspect="分支、条件、状态迁移与异常路径覆盖", framework="coverage.py / gcov / llvm-cov",
         cmds=["coverage run -m pytest && coverage report -m", "gcov -b -c build/obj/*.gcda", "llvm-cov export -summary-only build/coverage.json", "pytest --cov=src --cov-branch --cov-fail-under=80"],
         targets=[("branch-else","else 分支"),("mcdc-condition","组合条件"),("state-transition","状态迁移"),("data-flow","数据流 def-use"),("exception-path","异常路径"),("interrupt-path","中断路径"),("concurrency-interleave","并发交错"),("config-matrix","配置矩阵"),("platform-ifdef","平台条件编译"),("recovery-path","故障恢复路径")],
         assertion="按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率",
         failure="总覆盖率 82% 但本次新增分支一行未测"),
    dict(key="flaky", label="Flaky 测试治理", aspect="随机、时间、端口、顺序与资源隔离", framework="pytest-repeat / pytest-randomly / JUnit 5",
         cmds=["pytest -q --count=20 -p no:randomly", "pytest -q -p randomly --randomly-seed=1234", "pytest --durations=10", "pytest -q --lf"],
         targets=[("random-seed","随机种子"),("time-timezone","时间与时区"),("port-collision","端口冲突"),("temp-dir","临时目录"),("network-race","网络竞态"),("order-dependency","执行顺序依赖"),("async-timer","异步定时器"),("resource-leak","资源泄漏"),("locale-unicode","区域与编码"),("clock-skew","时钟偏移")],
         assertion="失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动",
         failure="重试后偶尔通过就算修复，没有定位根因"),
    dict(key="data", label="测试数据、夹具与测试替身", aspect="工厂、假时钟、Fake HAL、快照与 teardown", framework="pytest fixture / unittest.mock / CMock",
         cmds=["pytest -q -k fixture", "pytest --setup-show", "ceedling test:all", "pytest -q --snapshot-update"],
         targets=[("record-factory","测试数据工厂"),("fixture-teardown","夹具清理"),("fake-clock","假时钟"),("fake-gpio","Fake GPIO HAL"),("stub-network","网络 Stub"),("spy-logger","日志 Spy"),("golden-snapshot","黄金快照"),("seeded-property","带种子属性数据"),("tmp-workspace","临时工作区"),("deterministic-id","确定性 ID")],
         assertion="测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状",
         failure="用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"),
    dict(key="embedded", label="嵌入式 HAL mock、HIL 与协议测试", aspect="寄存器位域、DMA/定时器、RTOS 与 CI 门禁", framework="Unity + CMock / pytest-embedded / Renode",
         cmds=["ceedling test:all", "pytest --embedded-services esp,idf --target esp32s3 -q", "renode --execute tests/hil.resc", "pytest -q --junitxml=reports/ci.xml"],
         targets=[("hal-mock","HAL mock 序列"),("hil-pytest","HIL 台架 pytest"),("register-rmw","寄存器读改写"),("w1c-flags","W1C 中断标志"),("dma-align","DMA 对齐"),("timer-prescaler","定时器预分频"),("watchdog-window","窗口看门狗"),("frame-vectors","协议分帧测试向量"),("priority-ceiling","优先级天花板"),("ci-junit-gate","CI JUnit 与变更行覆盖率门禁")],
         assertion="主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果",
         failure="HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"),
]

D06_DEEPEN_CATS = [
    ("unit", "单元测试审查", ["mock-过度", "断言过弱", "参数化缺失", "异常路径遗漏", "测试命名", "夹具共享", "私有方法耦合", "测试逻辑分支", "魔法常量", "回归重复"]),
    ("integration-e2e", "集成测试审查", ["环境硬编码", "清理不彻底", "超时缺失", "重试掩盖", "契约漂移", "测试数据污染", "端口占用", "服务启动竞态", "响应只判状态", "失败截图缺失"]),
    ("spec", "规格测试审查", ["追踪断裂", "验收模糊", "重复用例", "需求漂移", "Gherkin 步骤过细", "契约版本未锁", "错误码未覆盖", "非功能缺测", "回滚未测", "规格与实现不同步"]),
    ("boundary", "边界测试审查", ["端点遗漏", "类型宽度", "空集合", "超长一字节", "浮点精度", "零值与负值", "并发上限", "分区边界", "时间回绕", "字符串编码"]),
    ("tdd", "TDD 过程审查", ["先写实现", "红未确认", "一次改太多", "重构无保护", "测试过拟合", "提交粒度过大", "重复测试", "快照滥用", "跳过测试", "回滚未验证"]),
    ("property", "属性与变异审查", ["种子丢失", "生成器过窄", "不变量错误", "慢测试", "收缩失败", "等价变异", "变异分母失真", "只测纯函数", "状态机未建模", "随机测试不稳定"]),
    ("coverage", "覆盖率审查", ["总覆盖误判", "忽略分支", "忽略异常", "忽略平台条件", "忽略变更行", "测试代码计入", "死代码掩盖", "覆盖率作弊", "生成代码污染", "盲区无清单"]),
    ("flaky", "Flaky 审查", ["重试掩盖", "时间依赖", "端口写死", "顺序耦合", "异步 sleep", "共享全局态", "并发数据竞争", "外部网络依赖", "随机无种子", "未隔离用户目录"]),
    ("data-mock", "数据与替身审查", ["假数据过真", "mock 过宽", "teardown 漏删", "快照未归一化", "工厂不确定", "全局单例残留", "假时钟未恢复", "stub 未校验调用", "私有接口 mock", "共享夹具污染"]),
    ("ci-gate", "CI 与回归门禁审查", ["JUnit 解析漏 error", "变更行分母错误", "跳过算通过", "超时无上限", "缓存脏命中", "并行端口冲突", "重试掩盖失败", "阈值随意调整", "门禁绕过提交", "报告未归档"]),
]

def d06_specs():
    specs = []
    all_new = []
    for ci, cat in enumerate(D06_NEW_CATS):
        for ti, (slug, zh) in enumerate(cat["targets"]):
            idx = ci * 10 + ti + 1
            seq = idx
            fname = "r06-%03d-d06-%s-%s.md" % (seq, cat["key"], slug)
            code = "D06-new-%03d" % seq
            title = "%s：%s 的%s" % (cat["label"], zh, cat["aspect"])
            specs.append(dict(module="D06", dir="d06-ai-testing", kind="new", seq=seq,
                filename=fname, path="d06-ai-testing/" + fname, title=title, code=code,
                slug="%s-%s" % (cat["key"], slug), topic_tags=[cat["key"], slug.split("-")[0]],
                data=dict(cat=cat, cat_key=cat["key"], target_slug=slug, target_zh=zh, idx=idx, mode="new")))
            all_new.append(specs[-1])
    # 100 独立深化：对应 new 0..99
    for di, (ckey, clabel, issues) in enumerate(D06_DEEPEN_CATS):
        cat = [c for c in D06_NEW_CATS if c["key"] == ckey or (ckey == "data-mock" and c["key"] == "data") or (ckey == "ci-gate" and c["key"] == "embedded")][0]
        if ckey == "ci-gate":
            # 用 embedded 前 9 + 1 个 ci 主题，映射到 new 90..99? 保持每类 10 篇，基底仍 new di*10+ti
            pass
        for ti in range(10):
            base = all_new[di * 10 + ti]
            seq = di * 10 + ti + 1
            slug_src = base["slug"]
            iss = issues[ti]
            fname = "r06-deepen-%03d-d06-%s.md" % (seq, slug_src)
            code = "D06-deepen-%03d" % seq
            title = "深化：%s·%s 的 AI 生成测试审查与失败修复——%s" % (cat["label"], base["data"]["target_zh"], iss)
            specs.append(dict(module="D06", dir="d06-ai-testing", kind="deepen", seq=seq,
                filename=fname, path="d06-ai-testing/" + fname, title=title, code=code,
                slug=slug_src, topic_tags=[cat["key"], "review", "failure-fix"],
                base_path=base["path"], base_code=base["code"],
                data=dict(cat=cat, cat_key=cat["key"], target_slug=base["data"]["target_slug"], target_zh=base["data"]["target_zh"],
                          idx=100 + seq, issue=iss, mode="deepen", base_title=base["title"], deepen_cat=clabel)))
    return specs

# ---------------- 其它模块主题矩阵 ----------------
D02_DOMAINS = [("unit-test","单元测试任务书"),("integration-e2e","集成/E2E 测试"),("property-mutation","属性与变异测试"),("embedded-hil","嵌入式 HIL 测试"),("ci-regression","CI 回归门禁")]
D02_METHODS = [("task-brief","任务书五件套"),("context-budget","上下文预算与分层"),("few-shot","Few-shot 与反例"),("output-schema","结构化输出 Schema"),("injection-gate","注入隔离与验收")]
D03_DOMAINS = [("unit","单元测试策略"),("integration","集成测试"),("property","属性与变异测试"),("hil","嵌入式 HIL"),("ci","CI 回归门禁")]
D03_ARTIFACTS = [("prd","PRD 与验收标准"),("adr","ADR 决策记录"),("contract","接口契约"),("gherkin","Given-When-Then 验收"),("test-plan","测试计划与追踪")]
D05_DOMAINS = [("unit-fail","单元测试失败定位"),("contract-fail","集成与契约失败"),("property-shrink","属性反例缩小"),("mutation-survivor","变异体存活分析"),("coverage-blindspot","覆盖率盲区定位"),("flaky-repro","Flaky 复现"),("sanitizer-memory","内存与 UB Sanitizer"),("concurrency-race","并发与竞态"),("hardfault-hil","HardFault 与 HIL"),("ci-env-diff","CI 环境差异")]
D05_TECHS = [("min-repro","最小复现已观测证据"),("hypothesis-bisect","假设迭代与二分定位"),("context-pack","调试上下文打包与修复验证")]
D07_TOPICS = ["diff-checklist","semantic-error","boundary-miss","security-review","concurrency-race","leak-handle","license-sbom","test-quality-review","ai-generated-test-review","error-handling","api-compat","prompt-injection-code","secret-leak","dependency-confusion","unsafe-rust-ffi","c-idf","register-access","interrupt-safety","dma-cache","rtos-priority","ota-rollback","log-redaction","numeric-overflow","off-by-one","review-human-arbitration"]
D07_ZH = {"diff-checklist":"diff 阅读顺序与审查清单","semantic-error":"语义错误","boundary-miss":"边界条件遗漏","security-review":"权限与注入安全","concurrency-race":"并发竞态","leak-handle":"句柄与内存泄漏","license-sbom":"许可证与 SBOM","test-quality-review":"测试断言质量","ai-generated-test-review":"AI 生成测试审查","error-handling":"错误码与降级","api-compat":"API 兼容性","prompt-injection-code":"仓库提示注入","secret-leak":"密钥与日志泄露","dependency-confusion":"依赖混淆与供应链","unsafe-rust-ffi":"unsafe 与 FFI 边界","c-idf":"C 与 ESP-IDF 内存生命周期","register-access":"寄存器访问与 volatile","interrupt-safety":"中断上下文安全","dma-cache":"DMA 与 Cache 一致性","rtos-priority":"RTOS 优先级与栈","ota-rollback":"OTA 签名与回滚","log-redaction":"日志脱敏","numeric-overflow":"数值溢出与单位","off-by-one":"off-by-one 边界","review-human-arbitration":"AI 初审与人类裁决"}
D08_TOPICS = [("big-refactor-steps","大重构拆步与检查点"),("api-migration","API 迁移与兼容层"),("framework-migration","框架/SDK 迁移"),("legacy-understanding","遗留代码依赖地图"),("c-to-rust","C 到 Rust 迁移"),("test-protection-net","测试保护网建立"),("rollback-feature-flag","回滚与特性开关"),("dead-code-removal","死代码与重复逻辑清理"),("config-migration","配置与数据迁移"),("performance-regression","性能回归验收")]
D09_TOPICS = [("mcp-test-runner","MCP 测试运行器工具"),("mcp-coverage-tool","MCP 覆盖率与报告工具"),("mcp-serial-tool","MCP 串口与日志工具"),("mcp-datasheet-search","MCP 数据手册检索工具"),("mcp-register-map","MCP 寄存器映射查询"),("mcp-ota-publish","MCP OTA 发布与回滚工具"),("mcp-ci-logs","MCP CI 日志分析工具"),("tool-description-schema","工具描述与参数 Schema"),("tool-min-privilege","工具最小授权"),("tool-sandbox","工具沙箱与网络出口"),("multi-agent-review","多 Agent 评审与交接"),("skills-test-authoring","测试类 Skill 编写"),("skill-conflict-arbitration","多 Skill 冲突裁决")]
D10_TOPICS = [("spec-chunking","规范文档切分"),("register-manual-index","寄存器手册索引"),("log-retrieval","日志与抓包检索"),("error-code-kb","错误码知识库"),("version-diff-kb","版本差异知识库"),("citation-grounding","引用溯源与拒答"),("embedding-selection","Embedding 模型选型"),("hybrid-rerank","混合检索与重排"),("permission-isolation","知识库权限隔离"),("offline-incremental","离线索引与增量更新")]
D11_TOPICS = [("local-vs-cloud-test","本地与云端测试生成取舍"),("long-context-logs","长上下文日志分析"),("quantization-quality","GGUF 量化与质量"),("tool-calling-reliability","工具调用稳定性"),("structured-output","结构化输出稳定性"),("chinese-terminology","中文术语一致性"),("private-data-boundary","私有数据边界"),("offline-intranet","离线内网部署"),("latency-cost-routing","延迟与成本路由"),("model-fallback","模型降级与回退")]
D12_TOPICS = [("token-metering-tests","测试任务 token 计量"),("log-compression-budget","长日志压缩预算"),("prompt-cache","提示缓存复用"),("batch-test-gen","批量测试生成编排"),("budget-alarm","预算告警与熔断"),("team-quota-pool","团队配额池"),("retry-cost","重试与失败预算"),("model-tier-routing","模型分级路由"),("cost-attribution","成本归因核算"),("subscription-vs-api","订阅与 API 成本对照")]
D13_TOPICS = [("secret-leak-triage","密钥泄露应急"),("test-data-privacy","测试数据隐私"),("firmware-external-control","固件与原理图外发控制"),("license-audit","开源许可审计"),("mcp-min-permission","MCP 最小权限"),("sbom-supply-chain","SBOM 与供应链"),("audit-log-retention","审计日志留存"),("local-model-isolation","本地模型隔离"),("cloud-dpa","云服务 DPA 与留存条款"),("ota-signing-key","OTA 签名密钥"),("prompt-injection-redteam","提示注入红队"),("fixture-sanitization","夹具与快照脱敏")]
D14_TOPICS = [("register-address","寄存器地址与位域"),("protocol-field","协议字段与长度"),("test-api-existence","测试框架 API 存在性"),("assertion-behavior","断言库行为与参数顺序"),("coverage-claim","覆盖率数字与口径"),("mutation-score","变异杀死率口径"),("price-version-license","价格/版本/许可"),("datasheet-citation","数据手册章节引用"),("cli-flag","命令行参数与退出码"),("formula-unit","公式与单位换算"),("rtos-parameter","RTOS 优先级与栈参数"),("concurrency-claim","并发安全断言"),("cross-source-check","多来源交叉核验")]
D15_TOPICS = [("firmware-driver-gen","固件与驱动生成"),("datasheet-reading","Datasheet/参考手册阅读"),("register-clock-tree","寄存器与时钟树配置"),("rtos-priority","RTOS 优先级与调度"),("interrupt-safety","中断安全与临界区"),("dma-cache","DMA 与 Cache 一致性"),("uart-logic-analyzer","串口与逻辑分析仪协作"),("schematic-emc","原理图审查与 EMC"),("production-test","量产测试夹具与固件"),("hil-trace","HIL 跟踪与仪器证据")]
D16_TOPICS = [("agents-md-spec","AGENTS.md 与规则规范"),("task-decomposition","任务拆分与交接"),("ci-gates","CI 门禁与自动化检查"),("permission-tiers","权限分级与审批"),("code-ownership","代码所有权与评审责任"),("metrics","测试与交付度量"),("training","团队培训与能力矩阵"),("definition-of-done","Definition of Done"),("test-review-process","AI 测试审查流程"),("incident-handoff","事故复盘与交接")]
D18_TOPICS = [("test-plan-template","测试计划模板"),("regression-suite-checklist","回归套件清单"),("rtos-acceptance-checklist","RTOS 验收清单"),("hal-mock-checklist","HAL mock 检查清单"),("property-test-template","属性测试模板"),("mutation-report-template","变异测试报告模板"),("flaky-triage-template","Flaky 排查单"),("ai-review-checklist","AI 审查清单"),("security-license-checklist","安全与许可清单"),("hil-bringup-checklist","HIL Bring-up 清单"),("ota-release-checklist","OTA 发布清单"),("task-brief-template","测试任务书模板")]
D19_TOPICS = [("eval-set-design","评测任务集设计"),("test-agent-benchmark","测试 Agent 基准"),("repair-success-rate","修复成功率"),("mutation-eval","变异评测"),("coverage-eval","覆盖率评测"),("tool-comparison","工具横向对比"),("regression-gate","评测回归门禁"),("metric-dashboard","指标看板"),("annotation-consistency","标注一致性"),("upgrade-reeval","升级后再评测")]
D20_TOPICS = [("volatile-info-patrol","易变信息巡查"),("tool-version-change","工具版本变更"),("model-deprecation","模型下线与迁移"),("api-deprecation","API 弃用"),("dead-link-audit","死链巡检"),("stale-price-license","过期价格与许可清理"),("test-antipatterns","测试反模式修订"),("debug-antipatterns","调试反模式修订"),("review-antipatterns","审查反模式修订"),("changelog-feedback","版本日志与读者反馈")]

D17_MODULE_DIR = "d17-case-studies"

def make_topic_specs(module, dirname, kind, topics, label, data_builder):
    """topics: list of (slug, zh) or list of dict(slug,title,...)"""
    out = []
    for i, t in enumerate(topics):
        if isinstance(t, tuple):
            slug, zh = t
            extra = {}
        else:
            slug, zh, extra = t["slug"], t["zh"], t
        seq = i + 1
        fname = "r06-%03d-%s.md" % (seq, slug)
        code = "%s-new-%03d" % (module, seq)
        title = "%s：%s" % (label, zh)
        d = dict(module=module, dir=dirname, kind=kind, seq=seq, filename=fname,
                 path=dirname + "/" + fname, title=title, code=code, slug=slug,
                 topic_tags=extra.get("tags", [slug.split("-")[0]]), data=dict(extra, slug=slug, zh=zh, seq=seq, mode=kind))
        out.append(d)
    return out

def build_all_specs():
    """构建 A/B/C/D 中 D 分支全部 820 个 spec（含原位补强 50）。"""
    specs_by_mod = {}
    # D06
    specs_by_mod["D06"] = d06_specs()
    # D01 & D04：25 工具事实卡
    for mod, dirname, phrase in [("D01", "d01-overview-tools", "工具事实卡"), ("D04", "d04-editor-cli-agents", "编辑器/CLI 代理实战")]:
        arr = []
        for i, t in enumerate(TOOLS):
            name, slug, kind, cli, noninter, cfg, mcp, gate, lic, srcs = t
            seq = i + 1
            fname = "r06-%03d-%s.md" % (seq, slug)
            code = "%s-new-%03d" % (mod, seq)
            if mod == "D01":
                title = "%s：%s 的测试/CI 能力、权限与核验事实卡" % (name, phrase)
            else:
                title = "%s：%s 的非交互配置、权限沙箱与测试门禁" % (name, phrase)
            arr.append(dict(module=mod, dir=dirname, kind="new", seq=seq, filename=fname,
                path=dirname + "/" + fname, title=title, code=code, slug=slug,
                topic_tags=["tool", slug], source_keys=srcs,
                data=dict(tool=TOOL_BY_SLUG[slug], idx=seq, mode="new")))
        specs_by_mod[mod] = arr
    # D02
    arr = []
    for i, (d_en, d_zh) in enumerate(D02_DOMAINS):
        for j, (m_en, m_zh) in enumerate(D02_METHODS):
            seq = i * 5 + j + 1
            slug = "%s-%s" % (d_en[:3] if False else d_en, m_en)
            slug = "%s-%s" % (d_en, m_en)
            fname = "r06-%03d-%s.md" % (seq, slug)
            arr.append(dict(module="D02", dir="d02-context-prompting", kind="new", seq=seq, filename=fname,
                path="d02-context-prompting/" + fname, title="提示工程：%s 的%s" % (d_zh, m_zh),
                code="D02-new-%03d" % seq, slug=slug, topic_tags=[d_en, m_en],
                data=dict(domain_zh=d_zh, method_zh=m_zh, domain_en=d_en, method_en=m_en, idx=seq, mode="new")))
            arr[-1]["data"]["domain_en"] = d_en
    specs_by_mod["D02"] = arr
    # D03
    arr = []
    for i, (d_en, d_zh) in enumerate(D03_DOMAINS):
        for j, (a_en, a_zh) in enumerate(D03_ARTIFACTS):
            seq = i * 5 + j + 1
            slug = "%s-%s" % (d_en, a_en)
            fname = "r06-%03d-%s.md" % (seq, slug)
            arr.append(dict(module="D03", dir="d03-spec-driven", kind="new", seq=seq, filename=fname,
                path="d03-spec-driven/" + fname, title="规格驱动：%s 的%s" % (d_zh, a_zh),
                code="D03-new-%03d" % seq, slug=slug, topic_tags=[d_en, a_en],
                data=dict(domain_zh=d_zh, artifact_zh=a_zh, domain_en=d_en, artifact_en=a_en, idx=seq, mode="new")))
    specs_by_mod["D03"] = arr
    # D05
    arr = []
    for i, (d_en, d_zh) in enumerate(D05_DOMAINS):
        for j, (t_en, t_zh) in enumerate(D05_TECHS):
            seq = i * 3 + j + 1
            slug = "%s-%s" % (d_en, t_en)
            fname = "r06-%03d-%s.md" % (seq, slug)
            arr.append(dict(module="D05", dir="d05-ai-debugging", kind="new", seq=seq, filename=fname,
                path="d05-ai-debugging/" + fname, title="AI 辅助调试：%s 的%s" % (d_zh, t_zh),
                code="D05-new-%03d" % seq, slug=slug, topic_tags=[d_en, t_en],
                data=dict(domain_zh=d_zh, tech_zh=t_zh, domain_en=d_en, tech_en=t_en, idx=seq, mode="new")))
    specs_by_mod["D05"] = arr
    # D07-D20 simple topic lists
    simple = [
        ("D07", "d07-ai-code-review", "AI 辅助代码审查", D07_TOPICS, lambda s: D07_ZH[s]),
        ("D08", "d08-ai-refactoring", "AI 辅助重构与迁移", D08_TOPICS, None),
        ("D09", "d09-mcp-agent-skills", "MCP/Agent/Skills", D09_TOPICS, None),
        ("D10", "d10-knowledge-rag", "知识库与 RAG", D10_TOPICS, None),
        ("D11", "d11-model-selection", "模型选型", D11_TOPICS, None),
        ("D12", "d12-cost-quota", "成本与配额", D12_TOPICS, None),
        ("D13", "d13-security-compliance", "安全与合规", D13_TOPICS, None),
        ("D14", "d14-hallucination-verification", "幻觉与事实核验", D14_TOPICS, None),
        ("D15", "d15-embedded-hardware", "嵌入式与硬件场景", D15_TOPICS, None),
        ("D16", "d16-team-governance", "团队流程与治理", D16_TOPICS, None),
        ("D18", "d18-checklists-templates", "清单与模板库", D18_TOPICS, None),
        ("D19", "d19-evaluation-improvement", "评测与持续改进", D19_TOPICS, None),
        ("D20", "d20-maintenance-antipatterns", "维护与误区", D20_TOPICS, None),
    ]
    for mod, dirname, label, raw, zhm in simple:
        topics = []
        for item in raw:
            if isinstance(item, tuple):
                topics.append(item)
            else:
                topics.append((item, zhm(item) if zhm else item))
        specs_by_mod[mod] = make_topic_specs(mod, dirname, "new", topics, label, None)
    # D17 新写 15 + 独立深化 13（案例 1-15 新写，16-28 独立深化，29-30 原位）
    res = json.load(open(os.path.join(HERE, "r06_d17_results.json"), encoding="utf-8"))
    cases = res["cases"]
    arr = []
    for i in range(15):
        c = cases[i]
        seq = i + 1
        mod = "D17"
        fname = "r06-%03d-d17-%s.md" % (seq, c["slug"])
        arr.append(dict(module=mod, dir="d17-case-studies", kind="new", seq=seq, filename=fname,
            path="d17-case-studies/" + fname,
            title="主机模型实测：%s（%s）" % (c["title"], c["domain"]),
            code="D17-new-%03d" % seq, slug="d17-" + c["slug"], topic_tags=["host-model", "testing", c["slug"]],
            data=dict(case=c, idx=seq, mode="new")))
    for j in range(13):
        c = cases[15 + j]
        seq = j + 1
        fname = "r06-deepen-%03d-d17-%s.md" % (seq, c["slug"])
        arr.append(dict(module="D17", dir="d17-case-studies", kind="deepen", seq=seq, filename=fname,
            path="d17-case-studies/" + fname,
            title="深化实测：%s（%s）" % (c["title"], c["domain"]),
            code="D17-deepen-%03d" % seq, slug="d17-" + c["slug"], topic_tags=["host-model", "testing", "deepen", c["slug"]],
            data=dict(case=c, idx=15 + seq, mode="deepen")))
    specs_by_mod["D17"] = arr

    # 生成独立深化 360 + 原位补强 50
    all_specs = []
    for mod, dirname, label, n_new, n_indep, n_inplace, _ in MODULES:
        if mod == "D06":
            full = specs_by_mod["D06"]
            news = [x for x in full if x["kind"] == "new"]
            indeps = [x for x in full if x["kind"] == "deepen"]
            assert len(news) == n_new and len(indeps) == n_indep, (len(news), len(indeps))
            for s in indeps:
                base = next(x for x in news if x["path"] == s["base_path"])
                base.setdefault("deepen_links", []).append(s["path"])
            inplaces = []
            origs = INPLACE["D06"]
            for j, orig in enumerate(origs):
                base = news[(n_indep + j) % n_new]
                data = dict(base["data"]); data["mode"] = "inplace"; data["base_title"] = base["title"]
                inplaces.append(dict(module="D06", dir=dirname, kind="inplace", seq=j + 1,
                    filename=os.path.basename(orig), path=orig, orig_path=orig,
                    target_path=base["path"], target_code=base["code"], title=base["title"],
                    orig_title=None, code="D06-inplace-%02d" % (j + 1), slug=base["slug"],
                    topic_tags=list(base.get("topic_tags", [])) + ["inplace"], data=data))
                base.setdefault("inplace_links", []).append(orig)
            all_specs_special = news + indeps + inplaces
            all_specs.extend(all_specs_special)
            continue
        news = specs_by_mod[mod]
        pre_indeps = None
        if len(news) > n_new:
            pre_indeps = news[n_new:]
            news = news[:n_new]
            for i, ind in enumerate(pre_indeps):
                ind["base_path"] = news[i]["path"]
                ind["base_code"] = news[i]["code"]
                ind["data"]["mode"] = "deepen"
                news[i].setdefault("deepen_links", []).append(ind["path"])
        assert len(news) == n_new, (mod, len(news), n_new)
        # 独立深化
        indeps = []
        if pre_indeps is not None:
            indeps = pre_indeps[:n_indep]
        for i in range(0 if pre_indeps is not None else 0, n_indep):
            if pre_indeps is not None:
                break
            base = news[i]
            seq = i + 1
            if mod == "D17":
                # D17 的独立深化已在 specs_by_mod 中构造（13 个，对应案例 16-28）
                ind = news[n_new + i]
                ind["base_path"] = base["path"]
                ind["base_code"] = base["code"]
                ind["data"]["mode"] = "deepen"
                indeps.append(ind)
                continue
            slug = base["slug"]
            if mod == "D06":
                continue  # D06 独立深化已含在 d06_specs 里
            fname = "r06-deepen-%03d-%s.md" % (seq, slug)
            title = "深化：%s——R06 失败案例、复现验证与清单" % base["title"]
            if mod == "D01":
                title = "深化：%s 的测试门禁、失败回退与许可核验" % base["data"]["tool"]["name"]
            elif mod == "D04":
                title = "深化：%s 的非交互批量、权限回退与审计核验" % base["data"]["tool"]["name"]
            data = dict(base["data"])
            data["mode"] = "deepen"
            data["base_title"] = base["title"]
            ind = dict(base)
            ind.update(dict(kind="deepen", seq=seq, filename=fname, path=dirname + "/" + fname,
                            title=title, code="%s-deepen-%03d" % (mod, seq), slug=slug,
                            base_path=base["path"], base_code=base["code"],
                            topic_tags=list(base.get("topic_tags", [])) + ["deepen"], data=data))
            if mod == "D17":
                pass
            indeps.append(ind)
        # D06 独立深化已存在于 specs_by_mod["D06"] 后 100 个
        if mod == "D06":
            indeps = [s for s in news[n_new:] if s["kind"] == "deepen"]
            assert len(indeps) == n_indep, len(indeps)
        # 原位补强
        inplaces = []
        origs = INPLACE.get(mod, [])
        assert len(origs) == n_inplace, (mod, len(origs), n_inplace)
        for j, orig in enumerate(origs):
            target_idx = (n_indep + j) % n_new
            base = news[target_idx]
            data = dict(base["data"])
            data["mode"] = "inplace"
            data["base_title"] = base["title"]
            inplaces.append(dict(module=mod, dir=dirname, kind="inplace", seq=j + 1,
                filename=os.path.basename(orig), path=orig, orig_path=orig,
                target_path=base["path"], target_code=base["code"],
                title=base["title"], orig_title=None,
                code="%s-inplace-%02d" % (mod, j + 1), slug=base["slug"],
                topic_tags=list(base.get("topic_tags", [])) + ["inplace"],
                data=data))
            base.setdefault("inplace_links", []).append(orig)
        # 双向：new 页记录配套深化页
        for s in indeps:
            base = next(x for x in news if x["path"] == s["base_path"])
            base.setdefault("deepen_links", []).append(s["path"])
        all_specs.extend(news + indeps + inplaces)
    # 排序按模块顺序
    order = {m[0]: i for i, m in enumerate(MODULES)}
    all_specs.sort(key=lambda s: (order[s["module"]], 0 if s["kind"] == "new" else (1 if s["kind"] == "deepen" else 2), s["seq"]))
    return all_specs

if __name__ == "__main__":
    specs = build_all_specs()
    from collections import Counter
    print(len(specs), Counter(s["kind"] for s in specs))
    print(Counter(s["module"] for s in specs))
