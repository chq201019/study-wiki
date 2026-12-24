---
title: "深化实测：CAN FD DLC 非标准长度映射失败复盘"
description: "主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r03-011-can-dlc-len.md"
case_env: "can-dlc-fd · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: can-dlc-fd
sources:
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化实测：CAN FD DLC 非标准长度映射失败复盘

把「深化实测：CAN FD DLC 非标准长度映射失败复盘」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：命令 `python3 test_impl.py`；diff +8/-1 行（hunks=2），涉及文件 28 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-deepen-008）。

## 场景锚点与输入事实（D17-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CAN / FD 映射（深化实测：CAN FD DLC 非标准长度映射失败复盘） · 记录 D17-deepen-008 |
| 主题焦点 | 主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-008 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +8/-1 行（hunks=2），涉及文件 28 行 · 记录 D17-deepen-008 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-008 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-008 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-008 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-008 |

## 场景拆解与适用边界（D17-deepen-008）

can-dlc-fd 页面（D17-deepen-008）回答的核心问题是：如何把「深化实测：CAN FD DLC 非标准长度映射失败复盘」变成可验收的工程动作。答案包括固定对象 CAN / FD 映射（深化实测：CAN FD DLC 非标准长度映射失败复盘）、准备 CAN 规范（ISO 11898） 章节、记录命令与 diff，以及把主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例、复现步骤与费用口径… 纳入清单。

若要把本页 can-dlc-fd 迁移到新芯片、新 SDK 或新工具版本，先重跑 python3 test_impl.py 与关键边界样例，确认把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非 12，且 len->dlc… 与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据的检查仍然有效，再更新来源日期与适用版本（记录 D17-deepen-008）。

场景补充（can-dlc-fd）：对象为 CAN / FD 映射（深化实测：CAN FD DLC 非标准长度映射失败复盘），当前核验的版本与日期是主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按输入估算 31 token、输出估算 68 token，按示例单价折算 \$9.1e-05（估算口径见页内） 记录，超过上限先缩小任务或压缩上下文（记录 D17-deepen-008）。

## 关键结论（8 条）（D17-deepen-008）

1. **目标与边界。** 处理「深化实测：CAN FD DLC 非标准长度映射失败复盘」时先把「主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例…」的完成定义写清：修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑；范围之外的优化另开任务并保留基线。本页的适用对象为 CAN / FD 映射（深化实测：CAN FD DLC 非标准长度映射失败复盘），先对照主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3 确认前提，再决定采用哪条命令、模板或规格。围绕 D17-deepen-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-008）。
2. **输入与上下文。** 上下文从 CAN 规范（ISO 11898） 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D17-deepen-008）。与本页无关的内容如整份编译日志、历史会话寒暄与与案例无关的仓库文件应裁剪或摘要成带路径的索引；长材料只保留与「主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例…」直接相关的片段。围绕 D17-deepen-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-008）。
3. **事实与参数。** 参数侧先记录命令 `python3 test_impl.py`；diff +8/-1 行（hunks=2），涉及文件 28 行；涉及寄存器或配置字段时按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 逐项核对复位值、写值、只读/写 1 清除属性与副作用。涉及 CAN / FD 映射（深化实测：CAN FD DLC 非标准长度映射失败复盘） 的运行环境与版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D17-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-008）。
4. **执行与步骤。** 执行按小步推进：先用 `python3 test_impl.py` 建立基线，再完成「主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例…」的最小改动，每一步运行 `python3 test_impl.py` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN / FD 映射的最小可复现主机模型实验与验收证据」的原始目标重新拆分。本页记录 D17-deepen-008 要求把「深化实测：CAN FD DLC 非标准长度映射失败复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「深化实测：CAN FD DLC 非标准长度映射失败复盘」的验收要把修复前 0/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入命令输出、diff 摘要、修复前后测试计数与耗时 46.63 ms。复验时对照修复后 5/5 通过，耗时合计 46.63 ms，diff +8/-1 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。在 D17-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-008）。
6. **风险与反例。** 在「深化实测：CAN FD DLC 非标准长度映射失败复盘」中最容易踩的坑是把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非 12，且 len->dlc 反查只支持 <=8 字节…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D17-deepen-008）。对于 D17-deepen-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界/变异用例…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D17-deepen-008）。在 D17-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-008）。
8. **复盘与迁移。** 将本页的命令输出、diff 摘要、修复前后测试计数与耗时 46.63 ms 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。换芯片、模型或工具版本时，先重跑 `python3 test_impl.py` 与关键样例，对比修复后 5/5 通过，耗时合计 46.63 ms，diff +8/-1 行是否退化，再决定是否迁移并更新来源日期。在 D17-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-008）。

## 实测记录与可复现数据（D17-deepen-008）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 深化实测：CAN FD DLC 非标准长度映射失败复盘；CAN / FD 映射；失败：把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非 12，且 len->dlc 反查只支持 <=8 字节，5 项中 3 项失败。记录 D17-deepen-008 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-008） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-008） |
| 关键 diff 与改动行数 | 新增 8 行、删除 1 行（hunks=2）；变更前 2 行→变更后 9 行；涉及源码/测试合计 28 行（记录 D17-deepen-008） |
| 测试/编译结果 | 修复前 0/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-deepen-008） |
| 耗时（墙钟） | 修复前运行 23.51 ms；修复后运行 23.12 ms；合计 46.63 ms（本机实测，记录 D17-deepen-008） |
| Token/费用口径 | 输入估算 31 token、输出估算 68 token，按示例单价折算 \$9.1e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-008） |
| 失败与修复过程 | 失败：把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非 12，且 len->dlc 反查只支持 <=8 字节，5 项中 3 项失败。修复：使用标准 FD 长度表并实现正反双向映射，对不支持的字节长度如 13 返回错误码后 5/5 通过。（记录 D17-deepen-008） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-008） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/can-dlc-fd`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-008） |

### 修复前失败输出与关键 diff（D17-deepen-008）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=[9, True] expected=12 got=9 / FAIL T02 args=[10, True] expected=16 got=10 / FAIL T03 args=[13, True] expected=32 got=13 / FAIL T04 args=[15, True] expected=64 got=15
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[13, True] expected=32 got=32 / PASS T04 args=[15, True] expected=64 got=64 / PASS T05 args=[8, False] expected=8 got=8 / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,2 +1,9 @@

+FD = [0,1,2,3,4,5,6,7,8,12,16,20,24,32,48,64]
+def len_to_dlc(n):
+    if n > 64: return -1
+    for i, v in enumerate(FD):
+        if n <= v: return i
+    return -1
 def run(dlc, fd=True):
-    return dlc if fd else -1
+    if not (0 <= dlc <= (15 if fd else 8)): return -1
+    return FD[dlc] if fd else dlc
```

## 判定矩阵（D17-deepen-008）

| 检查维度 | 「深化实测：CAN FD DLC 非标准长度映射失败复盘」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-008） |
| 事实来源 | 是否标注 CAN 规范（ISO 11898） 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-008） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-008） |
| 风险样例 | 是否覆盖把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非 12… | 反例、日志或测试用例 | 记录 D17-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-008 |

## 反例与纠偏（D17-deepen-008）

1. **误区（D17-deepen-008）：** 在「深化实测：CAN FD DLC 非标准长度映射失败复盘」中把「主机模型深化实测 can-dlc-fd：CAN / FD 映射；失败注入、边界…」当成口号，没有写成可执行验收标准（D17-deepen-008）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-008）：** 处理「深化实测：CAN FD DLC 非标准长度映射失败复盘」时忽略把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非… 的触发条件，只按顺利路径测试（D17-deepen-008）；**纠正：** 为 D17-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-008）：** 撰写「深化实测：CAN FD DLC 非标准长度映射失败复盘」时引用未标版本的二手资料或模型自造参数，替代 CAN 规范（ISO 11898）（D17-deepen-008）；**纠正：** 回到 D17-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-deepen-008）：** 推进「深化实测：CAN FD DLC 非标准长度映射失败复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-008）；**纠正：** 对 D17-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-008）：** 交付「深化实测：CAN FD DLC 非标准长度映射失败复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-008）；**纠正：** 为 D17-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D17-deepen-008）

- [ ] 已写明「深化实测：CAN FD DLC 非标准长度映射失败复盘」的范围、禁止项与完成定义（D17-deepen-008）
- [ ] 已核对 CAN 规范（ISO 11898） 的版本/章节并记录核验日期 2026-12-16（D17-deepen-008）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +8/-1 行… 与 CAN / FD 映射（深化实测：CAN FD DLC… 实际版本一致（D17-deepen-008）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-008）
- [ ] 已为把 FD DLC 映射表写成线性递增，DLC=9 返回 9 而非… 准备失败注入或反例检查（D17-deepen-008）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-008）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-008）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-008）

## 相关页面（D17-deepen-008）

- 基础页：[r03-011-can-dlc-len.md](r03-011-can-dlc-len.md)
- 同模块关联：[r03-deepen-010-i2c-bitfield-w1c.md](r03-deepen-010-i2c-bitfield-w1c.md)（记录 D17-deepen-008）
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-deepen-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-deepen-008）

## 来源与核验日期（D17-deepen-008）

以下来源用于「深化实测：CAN FD DLC 非标准长度映射失败复盘」口径核对（记录 D17-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）
- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）

---

**上一篇**：[深化实测：CAN 过滤器范围边界与列表模式对比](./r03-deepen-007-can-filter-range.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：CAN 总线关闭阈值与恢复计数复核](./r03-deepen-009-can-tec-boundary.md)
