---
title: "Q15 饱和加法与乘累加溢出保护主机模型"
description: "主机模型深化实测 q15-clamp-deepen：控制 / 定点饱和；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-008-q15-clamp.md"
case_env: "q15-clamp-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: q15-clamp-deepen
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Q15 饱和加法与乘累加溢出保护主机模型

把「Q15 饱和加法与乘累加溢出保护主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D17-deepen-008：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 工程锚点表：Q15 饱和加法与乘累加溢出保护主机…（D17-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 控制 / 定点饱和（Q15 饱和加法与乘累加溢出保护主机模型） · 记录 D17-deepen-008 |
| 主题焦点 | 主机模型深化实测 q15-clamp-deepen：控制 / 定点饱和；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-008 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行 · 记录 D17-deepen-008 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-008 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-008 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-008 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-008 |

## 核验事实列表（D17-deepen-008）

- **事实 1：** 实测对象：q15-clamp-deepen「Q15 饱和加法与乘累加溢出保护主机模型」，领域控制 / 定点饱和，记录 D17-deepen-008
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `q15-clamp-deepen` 目录运行
- **事实 4：** diff 事实：+9/-1 行（hunks=1），涉及源码/测试共 29 行（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- **事实 6：** 耗时事实：修复前 33.0 ms，修复后 39.27 ms，合计 72.27 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 26 token、输出估算 63 token，折算 \$8.3e-05（示例单价口径）
- **事实 8：** 缺陷与修复：首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。修复：对 Q15 加法结果做 [−32768,32767] 饱和，校验两个操作数范围并返回 (sum, saturated)。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- **事实 10：** 来源与复现：STM32G4 参考手册 RM0440 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/q15-clamp-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：Q15 饱和加法与乘累加溢出保护主机…（D17-deepen-008）

这是一页可以照着执行的「Q15 饱和加法与乘累加溢出保护主机模型」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

从风险控制看，首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。必须前置检查；同时要防止把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。建议把两项写成失败注入或反例，并在 python3 test_impl.py 的复验记录中附上原始输出与结论（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。

对 q15-clamp-deepen 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。

## 交付要点（8 条）（D17-deepen-008）

1. **范围与完成定义。** 处理「Q15 饱和加法与乘累加溢出保护主机模型」时先把完成定义落成可执行条件：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；改动范围限定在控制 / 定点饱和的最小可复现主机模型实验与验收证据，不顺手重构无关模块。记录 D17-deepen-008 的对象为控制 / 定点饱和（Q15 饱和加法与乘累加溢出保护主机模型），范围为控制 / 定点饱和的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与主机模型深化实测 q15-clamp-deepen：控制 / 定点饱和；失败注入、边界… 直接相关的行号窗口。本页输入标识 q15-clamp-deepen，来源锚点 STM32G4 参考手册 RM0440，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-deepen-008：参数命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`python3 test_impl.py` 采集基线，修改后执行 `python3 test_impl.py` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。步骤记录 D17-deepen-008：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 72.27 ms，diff +9/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-deepen-008）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 72.27 ms。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。做一次故障注入，确认失败可复现且修复真实生效（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。反例记录（D17-deepen-008）：首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。边界记录（D17-deepen-008）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 26 token、输出估算 63 token，按示例单价折算 \$8.3e-05（估算口径见页内）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。复查安排（D17-deepen-008）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）。

### 实测记录与可复现数据（D17-deepen-008）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | Q15 饱和加法与乘累加溢出保护主机模型；控制 / 定点饱和；失败：首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。记录 D17-deepen-008 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-008） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-008） |
| 关键 diff 与改动行数 | 新增 9 行、删除 1 行（hunks=1）；变更前 2 行→变更后 10 行；涉及源码/测试合计 29 行（记录 D17-deepen-008） |
| 测试/编译结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-008） |
| 耗时（墙钟） | 修复前运行 33.0 ms；修复后运行 39.27 ms；合计 72.27 ms（本机实测，记录 D17-deepen-008） |
| Token/费用口径 | 输入估算 26 token、输出估算 63 token，按示例单价折算 \$8.3e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-008） |
| 失败与修复过程 | 失败：首版 Q15 加法直接返回 Python 整数，未饱和到 int16，也未校验输入类型范围。修复：对 Q15 加法结果做 [−32768,32767] 饱和，校验两个操作数范围并返回 (sum, saturated)。（记录 D17-deepen-008） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-008） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/q15-clamp-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-008） |

#### 控制台输出摘要（D17-deepen-008）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(30000, 2000) expected=(32000, False) got=(32000, False) / FAIL T02 args=(30000, 10000) expected=(32767, True) got=(40000, False) / FAIL T03 args=(-30000, -10000) expected=(-32768, True) got=(-40000, False) / FAIL T04 args=(40000, 1) expected='EXC:ValueError' got=(40001, False)
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(40000, 1) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(-32768, -1) expected=(-32768, True) got=(-32768, True) / PASS T06 args=(100, 200) expected=(300, False) got=(300, False) / PASS 6/6
```

#### 关键 diff（D17-deepen-008）

```diff
--- before

+++ after

@@ -1,2 +1,10 @@

 def run(a, b):
-    return (a + b, False)
+    if a < -32768 or a > 32767 or b < -32768 or b > 32767:
+        raise ValueError("q15")
+    v = a + b
+    sat = False
+    if v > 32767:
+        v = 32767; sat = True
+    if v < -32768:
+        v = -32768; sat = True
+    return (v, sat)
```

## 风险矩阵：Q15 饱和加法与乘累加溢出保护主机…（D17-deepen-008）

| 检查维度 | 「Q15 饱和加法与乘累加溢出保护主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-008） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-008） |
| 风险样例 | 是否覆盖首版 Q15 加法直接返回 Python 整数，未饱和到 int16… | 反例、日志或测试用例 | 记录 D17-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-008 |

## 失败样例（D17-deepen-008）

1. **误区（D17-deepen-008）：** 在「Q15 饱和加法与乘累加溢出保护主机模型」中把「主机模型深化实测 q15-clamp-deepen：控制 / 定点饱和…」当口号，没有写成可执行验收标准（D17-deepen-008）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-008）：** 处理「Q15 饱和加法与乘累加溢出保护主机模型」时忽略首版 Q15 加法直接返回 Python 整数，未饱和到… 的触发条件，只按顺利路径测试（D17-deepen-008）；**纠正：** 为 D17-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-008）：** 撰写「Q15 饱和加法与乘累加溢出保护主机模型」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D17-deepen-008）；**纠正：** 回到 D17-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-008）：** 推进「Q15 饱和加法与乘累加溢出保护主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-008）；**纠正：** 对 D17-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-008）：** 交付「Q15 饱和加法与乘累加溢出保护主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-008）；**纠正：** 为 D17-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D17-deepen-008）

- [ ] 已写明「Q15 饱和加法与乘累加溢出保护主机模型」的范围、禁止项与完成定义（D17-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +9/-1 行… 与控制 / 定点饱和（Q15 饱和加法与乘累加溢出保护主机模型… 实际版本一致（D17-deepen-008）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- [ ] 已为首版 Q15 加法直接返回 Python 整数，未饱和到… 准备失败注入或反例检查（D17-deepen-008）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）

## 参考与互链（D17-deepen-008）

- 基础页：[r04-008-q15-clamp.md](r04-008-q15-clamp.md)
- 同模块关联：[r04-deepen-011-encoder-quadrature-deepen.md](r04-deepen-011-encoder-quadrature-deepen.md)
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）

## 来源与核验日期（D17-deepen-008）

以下来源用于「Q15 饱和加法与乘累加溢出保护主机模型」口径核对（记录 D17-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）（补充：见「Q15 饱和加法与乘累加溢出保护主机模型」）

---

**上一篇**：[r04-deepen-007-motor-ramp-deepen](./r04-deepen-007-motor-ramp-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[带长度与校验字节的电源帧解析主机模型](./r04-deepen-009-crc8-frame-deepen.md)
