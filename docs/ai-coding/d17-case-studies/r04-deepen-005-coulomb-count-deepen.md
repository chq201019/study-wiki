---
title: "电量计 SOC 积分限幅与容量百分比主机模型"
description: "主机模型深化实测 coulomb-count-deepen：电池 / SOC 积分；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-005-coulomb-count.md"
case_env: "coulomb-count-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: coulomb-count-deepen
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电量计 SOC 积分限幅与容量百分比主机模型

「电量计 SOC 积分限幅与容量百分比主机模型」的讨论对象是电池 / SOC 积分（电量计 SOC 积分限幅与容量百分比主机模型），验收锚点为 `python3 test_impl.py`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D17-deepen-005：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景事实卡：电量计 SOC 积分限幅与容量百分比…（D17-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电池 / SOC 积分（电量计 SOC 积分限幅与容量百分比主机模型） · 记录 D17-deepen-005 |
| 主题焦点 | 主机模型深化实测 coulomb-count-deepen：电池 / SOC 积分；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-005 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行 · 记录 D17-deepen-005 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-005 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-005 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-005 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-005 |

## 10 条具体事实（D17-deepen-005）

- **事实 1：** 实测对象：coulomb-count-deepen「电量计 SOC 积分限幅与容量百分比主机模型」，领域电池 / SOC 积分，记录 D17-deepen-005
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `coulomb-count-deepen` 目录运行
- **事实 4：** diff 事实：+9/-1 行（hunks=1），涉及源码/测试共 29 行（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- **事实 5：** 测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- **事实 6：** 耗时事实：修复前 48.29 ms，修复后 39.63 ms，合计 87.92 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 40 token、输出估算 106 token，折算 \$0.000139（示例单价口径）
- **事实 8：** 缺陷与修复：首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。修复：按 consumed_mah/capacity_mah×100 四舍五入并限制到 0–100，校验容量、时间、电流与起始 SOC。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- **事实 10：** 来源与复现：nRF52840 产品规格书等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/coulomb-count-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：电量计 SOC 积分限幅与容量百分比…（D17-deepen-005）

「电量计 SOC 积分限幅与容量百分比主机模型」不假设读者已记住手册细节，因此把对象电池 / SOC 积分（电量计 SOC 积分限幅与容量百分比主机模型） 的关键寄存器/命令、来源版本与失败样例都写在本页。

实施时先记录基线：运行 python3 test_impl.py 保存退出码、输出摘要与时间；再按单变量原则处理主机模型深化实测 coulomb-count-deepen：电池 / SOC 积分；失败注入…。若出现首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。，停止叠加补丁，回到最小复现并对照官方来源修正（coulomb-count-deepen）。

若本页 coulomb-count-deepen 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 nRF52840 产品规格书核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-deepen-005 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D17-deepen-005）

1. **范围与完成定义。** 处理「电量计 SOC 积分限幅与容量百分比主机模型」时先把完成定义落成可执行条件：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；改动范围限定在电池 / SOC 积分的最小可复现主机模型实验与验收证据，不顺手重构无关模块。记录 D17-deepen-005 的对象为电池 / SOC 积分（电量计 SOC 积分限幅与容量百分比主机模型），范围为电池 / SOC 积分的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 为「电量计 SOC 积分限幅与容量百分比主机模型」准备证据索引时，先列 nRF52840 产品规格书的版本/章节/日期与本地仓库路径，再把命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行作为必带事实，避免整本手册倾倒进上下文。本页输入标识 coulomb-count-deepen，来源锚点 nRF52840 产品规格书，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 把「电量计 SOC 积分限幅与容量百分比主机模型」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D17-deepen-005：参数命令 `python3 test_impl.py`；diff +9/-1 行（hunks=1），源码与测试合计 29 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`python3 test_impl.py` 采集基线，修改后执行 `python3 test_impl.py` 比较修复前后输出，失败则回退到上一可复现点（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）。步骤记录 D17-deepen-005：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 87.92 ms，diff +9/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-deepen-005）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 87.92 ms。
6. **失败模式与纠偏。** 「电量计 SOC 积分限幅与容量百分比主机模型」的风险清单至少包含首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）。反例记录（D17-deepen-005）：首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「电量计 SOC 积分限幅与容量百分比主机模型」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D17-deepen-005）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 40 token、输出估算 106 token，按示例单价折算 \$0.000139（估算口径见页内）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）。复查安排（D17-deepen-005）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）。

### 实测记录与可复现数据（D17-deepen-005）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 电量计 SOC 积分限幅与容量百分比主机模型；电池 / SOC 积分；失败：首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。记录 D17-deepen-005 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-005） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-005） |
| 关键 diff 与改动行数 | 新增 9 行、删除 1 行（hunks=1）；变更前 2 行→变更后 10 行；涉及源码/测试合计 29 行（记录 D17-deepen-005） |
| 测试/编译结果 | 修复前 0/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-005） |
| 耗时（墙钟） | 修复前运行 48.29 ms；修复后运行 39.63 ms；合计 87.92 ms（本机实测，记录 D17-deepen-005） |
| Token/费用口径 | 输入估算 40 token、输出估算 106 token，按示例单价折算 \$0.000139；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-005） |
| 失败与修复过程 | 失败：首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100% 限幅。修复：按 consumed_mah/capacity_mah×100 四舍五入并限制到 0–100，校验容量、时间、电流与起始 SOC。（记录 D17-deepen-005） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-005） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/coulomb-count-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-005） |

#### 控制台输出摘要（D17-deepen-005）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=(1000, 3600, 2000, 500) expected=1000 got=1000000 / FAIL T02 args=(-500, 1800, 2000, 500) expected=375 got=-250000 / FAIL T03 args=(1000, 3600, 2000, 900) expected=1000 got=1000000 / FAIL T04 args=(-1000, 3600, 2000, 100) expected=0 got=-1000000
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(-1000, 3600, 2000, 100) expected=0 got=0 / PASS T05 args=(100, 0, 2000, 500) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(100, 10, 2000, 1001) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-deepen-005）

```diff
--- before

+++ after

@@ -1,2 +1,10 @@

 def run(avg_ma, seconds, capacity_mah, soc0_permille):
-    return int(avg_ma * seconds / 3.6)
+    if capacity_mah <= 0 or seconds <= 0:
+        raise ValueError("param")
+    if soc0_permille < 0 or soc0_permille > 1000:
+        raise ValueError("soc")
+    if avg_ma < -10000 or avg_ma > 10000:
+        raise ValueError("cur")
+    delta = avg_ma * seconds / 3600.0 / capacity_mah * 1000.0
+    soc = int(round(soc0_permille + delta))
+    return max(0, min(1000, soc))
```

## 验收判定表：电量计 SOC 积分限幅与容量百分比…（D17-deepen-005）

| 检查维度 | 「电量计 SOC 积分限幅与容量百分比主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-005） |
| 事实来源 | 是否标注 nRF52840 产品规格书版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-005） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-005） |
| 风险样例 | 是否覆盖首版直接用 mAh 作为百分比返回，未按容量换算且未做 0–100%… | 反例、日志或测试用例 | 记录 D17-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-005 |

## 失败样例（D17-deepen-005）

1. **误区（D17-deepen-005）：** 在「电量计 SOC 积分限幅与容量百分比主机模型」中把「主机模型深化实测 coulomb-count-deepen：电池 / SOC…」当口号，没有写成可执行验收标准（D17-deepen-005）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-005）：** 处理「电量计 SOC 积分限幅与容量百分比主机模型」时忽略首版直接用 mAh 作为百分比返回，未按容量换算且未做… 的触发条件，只按顺利路径测试（D17-deepen-005）；**纠正：** 为 D17-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-005）：** 撰写「电量计 SOC 积分限幅与容量百分比主机模型」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D17-deepen-005）；**纠正：** 回到 D17-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-005）：** 推进「电量计 SOC 积分限幅与容量百分比主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-005）；**纠正：** 对 D17-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-005）：** 交付「电量计 SOC 积分限幅与容量百分比主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-005）；**纠正：** 为 D17-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D17-deepen-005）

- [ ] 已写明「电量计 SOC 积分限幅与容量百分比主机模型」的范围、禁止项与完成定义（D17-deepen-005）
- [ ] 已核对 nRF52840 产品规格书的版本/章节并记录核验日期 2026-12-16（D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +9/-1 行… 与电池 / SOC 积分（电量计 SOC… 实际版本一致（D17-deepen-005）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- [ ] 已为首版直接用 mAh 作为百分比返回，未按容量换算且未做… 准备失败注入或反例检查（D17-deepen-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）

## 延伸页面（D17-deepen-005）

- 基础页：[r04-005-coulomb-count.md](r04-005-coulomb-count.md)
- 同模块关联：[r04-deepen-001-adc-scale-deepen.md](r04-deepen-001-adc-scale-deepen.md)
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）

## 来源与核验日期（D17-deepen-005）

以下来源用于「电量计 SOC 积分限幅与容量百分比主机模型」口径核对（记录 D17-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）（补充：见「电量计 SOC 积分限幅与容量百分比主机模型」）

---

**上一篇**：[电池 OCV 温度修正与查表边界主机模型](./r04-deepen-004-battery-ocv-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck 轻载效率表查值与最小压差裕量主机模型](./r04-deepen-006-buck-duty-deepen.md)
