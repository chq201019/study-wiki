---
title: "CAN 标识符掩码过滤器匹配主机模型"
description: "主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "can-filter-mask · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: can-filter-mask
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CAN 标识符掩码过滤器匹配主机模型

把「CAN 标识符掩码过滤器匹配主机模型」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…；验收以 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o…」为准（核验日期 2026-12-16，记录 D17-new-010）。

## 对象、参数与验收锚点（D17-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CAN / 过滤器（CAN 标识符掩码过滤器匹配主机模型） · 记录 D17-new-010 |
| 主题焦点 | 主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-010 |
| 关键参数/锚点 | 命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff +2/-1 行（hunks=1），涉及文件 19 行 · 记录 D17-new-010 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-010 |
| 主验证命令 | `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` · 记录 D17-new-010 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` 可重跑 · 记录 D17-new-010 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-010 |

## 场景拆解与适用边界（D17-new-010）

页面 can-filter-mask（D17-new-010）讨论的主题是「CAN 标识符掩码过滤器匹配主机模型」。实际落地时，把主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令、diff、测试… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档的当前版本与日期。

团队复用时，把 can-filter-mask 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对掩码匹配把 (id & mask) 与 (code | mask) 比较，掩码位为 0…、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 46 token、输出估算 42 token，按示例单价折算 \$6.4e-05（估算口径见页内），避免同类问题在 CAN / 过滤器（CAN 标识符掩码过滤器匹配主机模型） 上重复出现。

记录 D17-new-010 的复核提示：把 ESP-IDF ESP32-S3 TWAI(CAN) 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令、diff、测试… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 can-filter-mask。

## 方法要点（8 条）（D17-new-010）

1. **目标与边界。** 处理「CAN 标识符掩码过滤器匹配主机模型」时先把「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令…」的完成定义写清：修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c…；范围之外的优化另开任务并保留基线。本页的适用对象为 CAN / 过滤器（CAN 标识符掩码过滤器匹配主机模型），先对照主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3 确认前提，再决定采用哪条命令、模板或规格。在 D17-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-010）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 TWAI(CAN) 文档的版本/章节/访问记录，以及环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如整份编译日志、历史会话寒暄与与案例无关的仓库文件应裁剪或摘要成带路径的索引；长材料只保留与「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令…」直接相关的片段。围绕 D17-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-010）。
3. **事实与参数。** 参数侧先记录命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff…；涉及寄存器或配置字段时按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D17-new-010）。在本页场景下，先确认主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3 与硬件/仓库实际版本一致，再引用命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D17-new-010）。围绕 D17-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-010）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令…」→ 运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` → 归档证据；`gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「CAN 标识符掩码过滤器匹配主机模型」的结果。围绕 D17-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-010）。
5. **验证与证据。** 验证侧以 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` 为主命令，记录修复后 5/5 通过，耗时合计 191.79 ms，diff +2/-1 行，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D17-new-010）。在 D17-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-010）。
6. **风险与反例。** 最常见失误是把掩码匹配把 (id & mask) 与 (code | mask) 比较，掩码位为 0 时也要求相等，接收不到合法标准帧… 当成小问题跳过，结果在 CAN / 过滤器（CAN 标识符掩码过滤器匹配主机模型） 上表现为间歇性故障、重复返工或无法复现的回归。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令…」补一条回归用例。在 D17-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-010）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN 标识符掩码过滤器匹配主机模型」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D17-new-010）。对于 D17-new-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
8. **复盘与迁移。** 交付后在记录中写清「CAN 标识符掩码过滤器匹配主机模型」的适用边界、主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书、环境、命令…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。围绕 D17-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-010）。

## 实测记录与可复现数据（D17-new-010）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | CAN 标识符掩码过滤器匹配主机模型；CAN / 过滤器；失败：掩码匹配把 (id & mask) 与 (code \| mask) 比较，掩码位为 0 时也要求相等，接收不到合法标准帧，5 项中 3 项失败。记录 D17-new-010 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-010） |
| 完整命令 | `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`（记录 D17-new-010） |
| 关键 diff 与改动行数 | 新增 2 行、删除 1 行（hunks=1）；变更前 3 行→变更后 4 行；涉及源码/测试合计 19 行（记录 D17-new-010） |
| 测试/编译结果 | 修复前 3/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-new-010） |
| 耗时（墙钟） | 修复前运行 92.06 ms；修复后运行 99.73 ms；合计 191.79 ms（本机实测，记录 D17-new-010） |
| Token/费用口径 | 输入估算 46 token、输出估算 42 token，按示例单价折算 \$6.4e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-010） |
| 失败与修复过程 | 失败：掩码匹配把 (id & mask) 与 (code \| mask) 比较，掩码位为 0 时也要求相等，接收不到合法标准帧，5 项中 3 项失败。修复：改为 ((id & mask) == (code & mask)) 并限制 11 位标识符范围后 5/5 通过。（记录 D17-new-010） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-010） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/can-filter-mask`，运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`，对比修复前后测试计数、diff 与耗时（记录 D17-new-010） |

### 修复前失败输出与关键 diff（D17-new-010）

```text
# 修复前退出码 rc=1；输出尾行：
T01-T05 filter checks done / PASS 3/5
# 修复后退出码 rc=0；输出尾行：
T01-T05 filter checks done / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,3 +1,4 @@

 int can_filter_match(unsigned int id, unsigned int code, unsigned int mask) {
-    return (id & mask) == (code | mask);
+    if (id > 0x7FFu || code > 0x7FFu) return 0;
+    return (id & mask) == (code & mask);
 }
```

## 风险与证据矩阵（D17-new-010）

| 检查维度 | 「CAN 标识符掩码过滤器匹配主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-010） |
| 执行复现 | `gcc -O2 -Wall -Wextra -o test_impl impl.c…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-010） |
| 风险样例 | 是否覆盖掩码匹配把 (id & mask) 与 (code \| mask) 比较… | 反例、日志或测试用例 | 记录 D17-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-010 |

## 常见误区（D17-new-010）

1. **误区（D17-new-010）：** 在「CAN 标识符掩码过滤器匹配主机模型」中把「主机模型实测案例 can-filter-mask：CAN / 过滤器；任务书…」当成口号，没有写成可执行验收标准（D17-new-010）；**纠正：** 改写为运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c…` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall…，留档输出与未覆盖边界。
2. **误区（D17-new-010）：** 处理「CAN 标识符掩码过滤器匹配主机模型」时忽略掩码匹配把 (id & mask) 与 (code | mask)… 的触发条件，只按顺利路径测试（D17-new-010）；**纠正：** 为 D17-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-010）：** 撰写「CAN 标识符掩码过滤器匹配主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D17-new-010）；**纠正：** 回到 D17-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-new-010）：** 推进「CAN 标识符掩码过滤器匹配主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-010）；**纠正：** 对 D17-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-010）：** 交付「CAN 标识符掩码过滤器匹配主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-010）；**纠正：** 为 D17-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-010）

- [ ] 已写明「CAN 标识符掩码过滤器匹配主机模型」的范围、禁止项与完成定义（D17-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档的版本/章节并记录核验日期 2026-12-16（D17-new-010）
- [ ] 已确认关键参数命令 `gcc -O2 -Wall -Wextra -o test_impl… 与 CAN / 过滤器（CAN 标识符掩码过滤器匹配主机模型） 实际版本一致（D17-new-010）
- [ ] 已运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c…` 并保存输出、退出码或波形/日志证据（D17-new-010）
- [ ] 已为掩码匹配把 (id & mask) 与 (code | mask)… 准备失败注入或反例检查（D17-new-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-010）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-010）

## 关联阅读（D17-new-010）

- 配套深化页：[r03-deepen-007-can-filter-range.md](r03-deepen-007-can-filter-range.md)
- 同模块关联：[r03-001-i2c-address-rw.md](r03-001-i2c-address-rw.md)
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-new-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-new-010）

## 资料来源（D17-new-010）

以下来源用于「CAN 标识符掩码过滤器匹配主机模型」口径核对（记录 D17-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）

---

**上一篇**：[UART 波特率分频整数误差校验主机模型](./r03-009-uart-baud-div.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CAN 经典帧与 FD DLC 长度映射主机模型](./r03-011-can-dlc-len.md)
