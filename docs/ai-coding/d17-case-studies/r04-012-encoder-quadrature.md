---
title: "正交编码器 AB 相状态表与非法跳变检测主机模型"
description: "主机模型实测案例 encoder-quadrature：电机 / 编码器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "encoder-quadrature · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: encoder-quadrature
sources:
  - "ESP-IDF ESP32-S3 PCNT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 正交编码器 AB 相状态表与非法跳变检测主机模型

「正交编码器 AB 相状态表与非法跳变检测主机模型」不假设读者已记住手册细节，因此把对象电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D17-new-012：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 7/7 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 本页事实锚点：正交编码器 AB 相状态表与非法跳变…（D17-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型） · 记录 D17-new-012 |
| 主题焦点 | 主机模型实测案例 encoder-quadrature：电机 / 编码器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-012 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +11/-1 行（hunks=1），源码与测试合计 31 行 · 记录 D17-new-012 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-012 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-012 |
| 验收指标 | 修复前失败可复现、修复后 7/7 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-012 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-012 |

## 可核验事实清单（D17-new-012）

- **事实 1：** 实测对象：encoder-quadrature「正交编码器 AB 相状态表与非法跳变检测主机模型」，领域电机 / 编码器，记录 D17-new-012
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `encoder-quadrature` 目录运行
- **事实 4：** diff 事实：+11/-1 行（hunks=1），涉及源码/测试共 31 行
- **事实 5：** 测试事实：修复前 2/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7
- **事实 6：** 耗时事实：修复前 35.94 ms，修复后 35.38 ms，合计 71.32 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 36 token、输出估算 85 token，折算 \$0.000113（示例单价口径）
- **事实 8：** 缺陷与修复：首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。修复：按 00→01→11→10→00 状态表判定 +1/-1/0，跳变两位返回 ERR，AB 越界报错。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 PCNT 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/encoder-quadrature`，核验日期 2026-12-16

## 场景拆解与适用边界：正交编码器 AB 相状态表与非法跳变…（D17-new-012）

本页从工程落地角度拆解「正交编码器 AB 相状态表与非法跳变检测主机模型」，把「主机模型实测案例 encoder-quadrature：电机 / 编码器；任务书、环境、命令…」转成可执行的输入、动作、产物与证据，覆盖电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型）。

从风险控制看，首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。必须前置检查；同时要防止把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。建议把两项写成失败注入或反例，并在 python3 test_impl.py 的复验记录中附上原始输出与结论（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。

场景补充（encoder-quadrature）：对象为电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型），当前核验版本与日期是主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按输入估算 36 token、输出估算 85 token，按示例单价折算 \$0.000113（估算口径见页内） 记录（D17-new-012）。

## 核心操作要点（D17-new-012）

1. **范围与完成定义。** 面向「正交编码器 AB 相状态表与非法跳变检测主机模型」，先签任务卡再动手：完成条件为修复前失败可复现、修复后 7/7 测试通过且命令 `python3 test_impl.py` 可重跑，禁止修改与电机 / 编码器的最小可复现主机模型实验与验收证据无关的文件、配置与依赖。记录 D17-new-012 的对象为电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型），范围为电机 / 编码器的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 整理「正交编码器 AB 相状态表与非法跳变检测主机模型」输入时区分常驻规则、任务输入与按需证据三层：常驻层放环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…，按需层只给与命令 `python3 test_impl.py`；diff +11/-1 行（hunks=1），源码与测试合计 31 行相关的片段，整份编译日志、历史会话寒暄与与案例无关的仓库文件全部排除。本页输入标识 encoder-quadrature，来源锚点 ESP-IDF ESP32-S3 PCNT 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 把「正交编码器 AB 相状态表与非法跳变检测主机模型」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D17-new-012：参数命令 `python3 test_impl.py`；diff +11/-1 行（hunks=1），源码与测试合计 31 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 执行「正交编码器 AB 相状态表与非法跳变检测主机模型」时先把主机模型实测案例 encoder-quadrature：电机 / 编码器；任务书、环境、命令… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D17-new-012：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `python3 test_impl.py`：证据需包含修复后 7/7 通过，耗时合计 71.32 ms，diff +11/-1 行、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D17-new-012）：修复前失败可复现、修复后 7/7 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 71.32 ms。
6. **失败模式与纠偏。** 最常见失误是把首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。当成小问题跳过，结果在电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主机模型） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入。反例记录（D17-new-012）：首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。边界记录（D17-new-012）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 36 token、输出估算 85 token，按示例单价折算 \$0.000113（估算口径见页内）。
8. **归档复查与迁移。** 本页结论只适用于已核验的主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。复查安排（D17-new-012）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）。

### 实测记录与可复现数据（D17-new-012）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 正交编码器 AB 相状态表与非法跳变检测主机模型；电机 / 编码器；失败：首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。记录 D17-new-012 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-012） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-012） |
| 关键 diff 与改动行数 | 新增 11 行、删除 1 行（hunks=1）；变更前 2 行→变更后 12 行；涉及源码/测试合计 31 行（记录 D17-new-012） |
| 测试/编译结果 | 修复前 2/7 通过（rc=1）；修复后 7/7 通过（rc=0）；输出尾行：PASS 7/7（记录 D17-new-012） |
| 耗时（墙钟） | 修复前运行 35.94 ms；修复后运行 35.38 ms；合计 71.32 ms（本机实测，记录 D17-new-012） |
| Token/费用口径 | 输入估算 36 token、输出估算 85 token，按示例单价折算 \$0.000113；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-012） |
| 失败与修复过程 | 失败：首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变的非法状态。修复：按 00→01→11→10→00 状态表判定 +1/-1/0，跳变两位返回 ERR，AB 越界报错。（记录 D17-new-012） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-012） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/encoder-quadrature`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-012） |

#### 控制台输出摘要（D17-new-012）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(0, 1) expected=1 got=1 / FAIL T02 args=(1, 3) expected=1 got=-1 / PASS T03 args=(3, 2) expected=1 got=1 / FAIL T04 args=(1, 0) expected=-1 got=1
# 修复后退出码 rc=0；输出尾行：
PASS T05 args=(0, 3) expected='ERR' got='ERR' / PASS T06 args=(1, 1) expected=0 got=0 / PASS T07 args=(4, 0) expected='EXC:ValueError' got='EXC:ValueError' / PASS 7/7
```

#### 关键 diff（D17-new-012）

```diff
--- before

+++ after

@@ -1,2 +1,12 @@

 def run(prev_ab, curr_ab):
-    return 1 if (curr_ab ^ prev_ab) & 1 else -1
+    if prev_ab < 0 or prev_ab > 3 or curr_ab < 0 or curr_ab > 3:
+        raise ValueError("ab")
+    seq = [0, 1, 3, 2]
+    if prev_ab == curr_ab:
+        return 0
+    i = seq.index(prev_ab); j = seq.index(curr_ab)
+    if (i + 1) % 4 == j:
+        return 1
+    if (i - 1) % 4 == j:
+        return -1
+    return "ERR"
```

## 判定矩阵与证据：正交编码器 AB 相状态表与非法跳变…（D17-new-012）

| 检查维度 | 「正交编码器 AB 相状态表与非法跳变检测主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-012） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 PCNT 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-012） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-012） |
| 风险样例 | 是否覆盖首版只比较 A 相变化决定方向，丢失 B 相信息且未识别两位同时跳变… | 反例、日志或测试用例 | 记录 D17-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-012 |

## 反例与修正（D17-new-012）

1. **误区（D17-new-012）：** 在「正交编码器 AB 相状态表与非法跳变检测主机模型」中把「主机模型实测案例 encoder-quadrature：电机 / 编码器…」当口号，没有写成可执行验收标准（D17-new-012）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 7/7 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-012）：** 处理「正交编码器 AB 相状态表与非法跳变检测主机模型」时忽略首版只比较 A 相变化决定方向，丢失 B… 的触发条件，只按顺利路径测试（D17-new-012）；**纠正：** 为 D17-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-012）：** 撰写「正交编码器 AB 相状态表与非法跳变检测主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 PCNT 文档（D17-new-012）；**纠正：** 回到 D17-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-012）：** 推进「正交编码器 AB 相状态表与非法跳变检测主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-012）；**纠正：** 对 D17-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-012）：** 交付「正交编码器 AB 相状态表与非法跳变检测主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-012）；**纠正：** 为 D17-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D17-new-012）

- [ ] 已写明「正交编码器 AB 相状态表与非法跳变检测主机模型」的范围、禁止项与完成定义（D17-new-012）
- [ ] 已核对 ESP-IDF ESP32-S3 PCNT 文档的版本/章节并记录核验日期 2026-12-16（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +11/-1 行… 与电机 / 编码器（正交编码器 AB 相状态表与非法跳变检测主… 实际版本一致（D17-new-012）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- [ ] 已为首版只比较 A 相变化决定方向，丢失 B… 准备失败注入或反例检查（D17-new-012）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）

## 关联页面（D17-new-012）

- 配套深化页：[r04-deepen-011-encoder-quadrature-deepen.md](r04-deepen-011-encoder-quadrature-deepen.md)
- 同模块关联：[r04-005-coulomb-count.md](r04-005-coulomb-count.md)（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）

## 来源与核验日期（D17-new-012）

以下来源用于「正交编码器 AB 相状态表与非法跳变检测主机模型」口径核对（记录 D17-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 PCNT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）（补充：见「正交编码器 AB 相状态表与非法跳变检测主机模型」）

---

**上一篇**：[NTC/温度传感器 ADC 换算与过温保护主机模型](./r04-011-thermal-protect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多路电源上电时序与间隔校验主机模型](./r04-013-power-seq.md)
