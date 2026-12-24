---
title: "深化实测：I2C 重试与总线超时联动失败复盘"
description: "主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r03-002-i2c-nack-retry.md"
case_env: "i2c-retry-timeout · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: i2c-retry-timeout
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化实测：I2C 重试与总线超时联动失败复盘

面对「深化实测：I2C 重试与总线超时联动失败复盘」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界/变异用例…」展开。本页锚点：命令 `python3 test_impl.py`；diff +8/-1 行（hunks=1），涉及文件 28 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-deepen-002）。

## 本页锚点与事实参数（D17-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘） · 记录 D17-deepen-002 |
| 主题焦点 | 主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-002 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +8/-1 行（hunks=1），涉及文件 28 行 · 记录 D17-deepen-002 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-002 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-002 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-002 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-002 |

## 场景拆解与适用边界（D17-deepen-002）

i2c-retry-timeout 页面（D17-deepen-002）回答的核心问题是：如何把「深化实测：I2C 重试与总线超时联动失败复盘」变成可验收的工程动作。答案包括固定对象 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘）、准备 ESP-IDF ESP32-S3 I2C 文档章节、记录命令与 diff，以及把主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界/变异用例… 纳入清单。

本页 i2c-retry-timeout 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界/变异用例… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档核对并标注验证方式（记录 D17-deepen-002）。

场景补充（i2c-retry-timeout）：对象为 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘），当前核验的版本与日期是主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按输入估算 38 token、输出估算 61 token，按示例单价折算 \$8.5e-05（估算口径见页内） 记录，超过上限先缩小任务或压缩上下文（记录 D17-deepen-002）。

## 核心要点（D17-deepen-002）

1. **目标与边界。** 「深化实测：I2C 重试与总线超时联动失败复盘」的目标不是堆叠术语，而是把「主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘），所有结论都要落到命令 `python3 test_impl.py`；diff +8/-1 行（hunks=1），涉及文件 28 行与一条可执行的验收命令上，而不是停留在概念解释。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D17-deepen-002）。把整份编译日志、历史会话寒暄与与案例无关的仓库文件排除在主上下文之外，用文件路径和行号按需引用，保证「深化实测：I2C 重试与总线超时联动失败复盘」的每次判断都能回溯到原始证据。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
3. **事实与参数。** 本页涉及的事实字段包括命令 `python3 test_impl.py`；diff +8/-1 行（hunks=1），涉及文件 28 行与环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16。涉及 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘） 的运行环境与版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界…」→ 运行 `python3 test_impl.py` → 归档证据；`python3 test_impl.py` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D17-deepen-002）。本页记录 D17-deepen-002 要求把「深化实测：I2C 重试与总线超时联动失败复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑：修复前 3/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D17-deepen-002）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化实测：I2C 重试与总线超时联动失败复盘」的遗留清单中跟踪到关闭；证据存放位置统一。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
6. **风险与反例。** 最常见失误是把重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms 时总耗时超 100 ms 仍继续重试。当成小问题跳过，结果在 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘） 上表现为间歇性故障、重复返工或无法复现的回归。反例：把把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D17-deepen-002）。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D17-deepen-002）。在 D17-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-002）。
8. **复盘与迁移。** 交付后在记录中写清「深化实测：I2C 重试与总线超时联动失败复盘」的适用边界、主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时；失败注入、边界… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `python3 test_impl.py` 与关键样例，对比修复后 5/5 通过，耗时合计 51.32 ms，diff +8/-1 行是否退化，再决定是否迁移并更新来源日期。对于 D17-deepen-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。

## 实测记录与可复现数据（D17-deepen-002）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 深化实测：I2C 重试与总线超时联动失败复盘；I2C / 重试与超时；失败：重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms 时总耗时超 100 ms 仍继续重试。记录 D17-deepen-002 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-002） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-002） |
| 关键 diff 与改动行数 | 新增 8 行、删除 1 行（hunks=1）；变更前 2 行→变更后 9 行；涉及源码/测试合计 28 行（记录 D17-deepen-002） |
| 测试/编译结果 | 修复前 3/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-deepen-002） |
| 耗时（墙钟） | 修复前运行 27.83 ms；修复后运行 23.49 ms；合计 51.32 ms（本机实测，记录 D17-deepen-002） |
| Token/费用口径 | 输入估算 38 token、输出估算 61 token，按示例单价折算 \$8.5e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-002） |
| 失败与修复过程 | 失败：重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms 时总耗时超 100 ms 仍继续重试。修复：增加 elapsed_ms 预算判断并在每次重试前检查 remaining，超过总预算立即返回超时错误后 5/5 通过。（记录 D17-deepen-002） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-002） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/i2c-retry-timeout`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-002） |

### 修复前失败输出与关键 diff（D17-deepen-002）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=[0, 3, 40, 100] expected=1 got=1 / PASS T02 args=[1, 3, 40, 100] expected=2 got=2 / FAIL T03 args=[2, 3, 40, 100] expected=-1 got=3 / PASS T04 args=[0, 0, 40, 100] expected=0 got=0
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[2, 3, 40, 100] expected=-1 got=-1 / PASS T04 args=[0, 0, 40, 100] expected=0 got=0 / PASS T05 args=[5, 3, 10, 25] expected=-1 got=-1 / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,2 +1,9 @@

 def run(nack, max_retry=3, per_ms=40, budget=100):
-    return min(nack + 1, max_retry)
+    used = 0
+    for i in range(max_retry):
+        if used + per_ms > budget:
+            return -1
+        used += per_ms
+        if i >= nack:
+            return i + 1
+    return -max_retry
```

## 对照表与判定矩阵（D17-deepen-002）

| 检查维度 | 「深化实测：I2C 重试与总线超时联动失败复盘」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-002） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-002） |
| 风险样例 | 是否覆盖重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms… | 反例、日志或测试用例 | 记录 D17-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-002 |

## 常见误区与纠正（D17-deepen-002）

1. **误区（D17-deepen-002）：** 在「深化实测：I2C 重试与总线超时联动失败复盘」中把「主机模型深化实测 i2c-retry-timeout：I2C / 重试与超时…」当成口号，没有写成可执行验收标准（D17-deepen-002）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-002）：** 处理「深化实测：I2C 重试与总线超时联动失败复盘」时忽略重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms… 的触发条件，只按顺利路径测试（D17-deepen-002）；**纠正：** 为 D17-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-002）：** 撰写「深化实测：I2C 重试与总线超时联动失败复盘」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D17-deepen-002）；**纠正：** 回到 D17-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-deepen-002）：** 推进「深化实测：I2C 重试与总线超时联动失败复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-002）；**纠正：** 对 D17-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-002）：** 交付「深化实测：I2C 重试与总线超时联动失败复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-002）；**纠正：** 为 D17-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D17-deepen-002）

- [ ] 已写明「深化实测：I2C 重试与总线超时联动失败复盘」的范围、禁止项与完成定义（D17-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-002）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +8/-1 行… 与 I2C / 重试与超时（深化实测：I2C 重试与总线超时联动失败复盘… 实际版本一致（D17-deepen-002）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-002）
- [ ] 已为重试预算按次数与总耗时两条线控制时只检查次数，单次耗时 40 ms… 准备失败注入或反例检查（D17-deepen-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-002）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-002）

## 延伸阅读（D17-deepen-002）

- 基础页：[r03-002-i2c-nack-retry.md](r03-002-i2c-nack-retry.md)
- 同模块关联：[r03-deepen-003-spi-jedec-endian.md](r03-deepen-003-spi-jedec-endian.md)（记录 D17-deepen-002）
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-deepen-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-deepen-002）

## 资料来源与核验（D17-deepen-002）

以下来源用于「深化实测：I2C 重试与总线超时联动失败复盘」口径核对（记录 D17-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）

---

**上一篇**：[深化实测：I2C 地址校验变异测试与边界注入](./r03-deepen-001-i2c-addr-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：SPI Flash JEDEC 字节序错位修复](./r03-deepen-003-spi-jedec-endian.md)
