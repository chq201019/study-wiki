---
title: "编码器计数溢出与毛刺抑制主机模型"
description: "主机模型深化实测 encoder-quadrature-deepen：电机 / 编码器计数；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-012-encoder-quadrature.md"
case_env: "encoder-quadrature-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: encoder-quadrature-deepen
sources:
  - "ESP-IDF ESP32-S3 PCNT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 编码器计数溢出与毛刺抑制主机模型

这是一页可以照着执行的「编码器计数溢出与毛刺抑制主机模型」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D17-deepen-011：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景锚点与输入事实：编码器计数溢出与毛刺抑制主机模型（D17-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电机 / 编码器计数（编码器计数溢出与毛刺抑制主机模型） · 记录 D17-deepen-011 |
| 主题焦点 | 主机模型深化实测 encoder-quadrature-deepen：电机 / 编码器计数；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-011 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +20/-1 行（hunks=1），源码与测试合计 40 行 · 记录 D17-deepen-011 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-011 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-011 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-011 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-011 |

## 具体事实（10 项）（D17-deepen-011）

- **事实 1：** 实测对象：encoder-quadrature-deepen「编码器计数溢出与毛刺抑制主机模型」，领域电机 / 编码器计数，记录 D17-deepen-011
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `encoder-quadrature-deepen` 目录运行
- **事实 4：** diff 事实：+20/-1 行（hunks=1），涉及源码/测试共 40 行
- **事实 5：** 测试事实：修复前 1/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- **事实 6：** 耗时事实：修复前 36.88 ms，修复后 36.44 ms，合计 73.32 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 38 token、输出估算 154 token，折算 \$0.000196（示例单价口径）
- **事实 8：** 缺陷与修复：首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。修复：缓存上一次 AB 与累计计数：合法 1 位跳变计 ±1 并在 ±2^31 回绕，非法跳变不改变计数返回 error。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 PCNT 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/encoder-quadrature-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：编码器计数溢出与毛刺抑制主机模型（D17-deepen-011）

「编码器计数溢出与毛刺抑制主机模型」不假设读者已记住手册细节，因此把对象电机 / 编码器计数（编码器计数溢出与毛刺抑制主机模型） 的关键寄存器/命令、来源版本与失败样例都写在本页。

若要把本页 encoder-quadrature-deepen 迁移到新芯片、新 SDK 或新工具版本，先重跑 python3 test_impl.py 与关键边界样例，确认首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据的检查仍然有效，再更新来源日期与适用版本（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）。

记录 D17-deepen-011 的复核提示：把 ESP-IDF ESP32-S3 PCNT 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及主机模型深化实测 encoder-quadrature-deepen：电机 / 编码器计数… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 encoder-quadrature-deepen。

## 关键要点（8 条）（D17-deepen-011）

1. **范围与完成定义。** 面向「编码器计数溢出与毛刺抑制主机模型」，先签任务卡再动手：完成条件为修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑，禁止修改与电机 / 编码器计数的最小可复现主机模型实验与验收证据无关的文件、配置与依赖。记录 D17-deepen-011 的对象为电机 / 编码器计数（编码器计数溢出与毛刺抑制主机模型），范围为电机 / 编码器计数的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 整理「编码器计数溢出与毛刺抑制主机模型」输入时区分常驻规则、任务输入与按需证据三层：常驻层放环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…，按需层只给与命令 `python3 test_impl.py`；diff +20/-1 行（hunks=1），源码与测试合计 40 行相关的片段，整份编译日志、历史会话寒暄与与案例无关的仓库文件全部排除。本页输入标识 encoder-quadrature-deepen，来源锚点 ESP-IDF ESP32-S3 PCNT 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +20/-1 行（hunks=1），源码与测试合计 40 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-deepen-011：参数命令 `python3 test_impl.py`；diff +20/-1 行（hunks=1），源码与测试合计 40 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 执行按小步推进：先运行 `python3 test_impl.py` 记录基线，再实施与主机模型深化实测 encoder-quadrature-deepen：电机 / 编码器计数… 相关的最小改动，每步运行 `python3 test_impl.py` 并保存退出码、输出摘要与耗时。步骤记录 D17-deepen-011：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 「编码器计数溢出与毛刺抑制主机模型」的通过标准不是“能跑”，而是修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D17-deepen-011）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 73.32 ms。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。做一次故障注入，确认失败可复现且修复真实生效（补充：见「编码器计数溢出与毛刺抑制主机模型」）。反例记录（D17-deepen-011）：首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「编码器计数溢出与毛刺抑制主机模型」）。
7. **权限数据与成本边界。** 数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「编码器计数溢出与毛刺抑制主机模型」）。边界记录（D17-deepen-011）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 38 token、输出估算 154 token，按示例单价折算 \$0.000196（估算口径见页内）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「编码器计数溢出与毛刺抑制主机模型」）。复查安排（D17-deepen-011）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「编码器计数溢出与毛刺抑制主机模型」）。

### 实测记录与可复现数据（D17-deepen-011）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 编码器计数溢出与毛刺抑制主机模型；电机 / 编码器计数；失败：首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。记录 D17-deepen-011 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-011） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-011） |
| 关键 diff 与改动行数 | 新增 20 行、删除 1 行（hunks=1）；变更前 2 行→变更后 21 行；涉及源码/测试合计 40 行（记录 D17-deepen-011） |
| 测试/编译结果 | 修复前 1/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-011） |
| 耗时（墙钟） | 修复前运行 36.88 ms；修复后运行 36.44 ms；合计 73.32 ms（本机实测，记录 D17-deepen-011） |
| Token/费用口径 | 输入估算 38 token、输出估算 154 token，按示例单价折算 \$0.000196；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-011） |
| 失败与修复过程 | 失败：首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛刺过滤。修复：缓存上一次 AB 与累计计数：合法 1 位跳变计 ±1 并在 ±2^31 回绕，非法跳变不改变计数返回 error。（记录 D17-deepen-011） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-011） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/encoder-quadrature-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-011） |

#### 控制台输出摘要（D17-deepen-011）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(0, 0, 1) expected=(1, 'OK') got=(1, 'OK') / FAIL T02 args=(0, 1, 0) expected=(-1, 'OK') got=(1, 'OK') / FAIL T03 args=(2147483647, 0, 1) expected=(-2147483648, 'OK') got=(2147483648, 'OK') / FAIL T04 args=(-2147483648, 1, 0) expected=(2147483647, 'OK') got=(-2147483647, 'OK')
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(-2147483648, 1, 0) expected=(2147483647, 'OK') got=(2147483647, 'OK') / PASS T05 args=(5, 0, 3) expected=(5, 'ERR') got=(5, 'ERR') / PASS T06 args=(5, 0, 4) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-deepen-011）

```diff
--- before

+++ after

@@ -1,2 +1,21 @@

 def run(count, prev_ab, curr_ab):
-    return (count + (1 if curr_ab != prev_ab else 0), "OK")
+    if count < -(1 << 31) or count > (1 << 31) - 1:
+        raise ValueError("count")
+    if prev_ab < 0 or prev_ab > 3 or curr_ab < 0 or curr_ab > 3:
+        raise ValueError("ab")
+    seq = [0, 1, 3, 2]
+    if prev_ab == curr_ab:
+        return (count, "OK")
+    i = seq.index(prev_ab); j = seq.index(curr_ab)
+    if (i + 1) % 4 == j:
+        d = 1
+    elif (i - 1) % 4 == j:
```

## 核对矩阵：编码器计数溢出与毛刺抑制主机模型（D17-deepen-011）

| 检查维度 | 「编码器计数溢出与毛刺抑制主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 PCNT 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-011） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-011） |
| 风险样例 | 是否覆盖首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数做毛… | 反例、日志或测试用例 | 记录 D17-deepen-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-011 |

## 易错点对照（D17-deepen-011）

1. **误区（D17-deepen-011）：** 在「编码器计数溢出与毛刺抑制主机模型」中把「主机模型深化实测 encoder-quadrature-deepen：电机…」当口号，没有写成可执行验收标准（D17-deepen-011）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-011）：** 处理「编码器计数溢出与毛刺抑制主机模型」时忽略首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数… 的触发条件，只按顺利路径测试（D17-deepen-011）；**纠正：** 为 D17-deepen-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-011）：** 撰写「编码器计数溢出与毛刺抑制主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 PCNT 文档（D17-deepen-011）；**纠正：** 回到 D17-deepen-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-011）：** 推进「编码器计数溢出与毛刺抑制主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-011）；**纠正：** 对 D17-deepen-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-011）：** 交付「编码器计数溢出与毛刺抑制主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-011）；**纠正：** 为 D17-deepen-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D17-deepen-011）

- [ ] 已写明「编码器计数溢出与毛刺抑制主机模型」的范围、禁止项与完成定义（D17-deepen-011）
- [ ] 已核对 ESP-IDF ESP32-S3 PCNT 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +20/-1 行… 与电机 / 编码器计数（编码器计数溢出与毛刺抑制主机模型） 实际版本一致（D17-deepen-011）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- [ ] 已为首版没有 32 位计数溢出回绕处理，也未对连续两次同向跳变才计数… 准备失败注入或反例检查（D17-deepen-011）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）

## 延伸阅读（D17-deepen-011）

- 基础页：[r04-012-encoder-quadrature.md](r04-012-encoder-quadrature.md)
- 同模块关联：[r04-deepen-009-crc8-frame-deepen.md](r04-deepen-009-crc8-frame-deepen.md)（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「编码器计数溢出与毛刺抑制主机模型」）

## 来源与核验日期（D17-deepen-011）

以下来源用于「编码器计数溢出与毛刺抑制主机模型」口径核对（记录 D17-deepen-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 PCNT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-011）（补充：见「编码器计数溢出与毛刺抑制主机模型」）

---

**上一篇**：[多串电芯均衡掩码与迟滞滞回主机模型](./r04-deepen-010-bms-balance-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT Remaining Length 变长编码主机模型](./r05-001-mqtt-remlen.md)
