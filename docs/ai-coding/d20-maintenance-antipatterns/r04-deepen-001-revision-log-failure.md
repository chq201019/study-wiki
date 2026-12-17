---
title: "深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r04", "维护与误区", "深化", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d20-maintenance-antipatterns/r04-001-revision-log.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘

本页从工程落地角度拆解「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」，把「失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04 实战」补充 ADC…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。 本页记录 D20-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页事实锚点：深化：过时工具/模型修订记录：ADC…（D20-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D20-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-001 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D20-deepen-001 · 记录 D20-deepen-001 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D20-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D20-deepen-001 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D20-deepen-001） · 记录 D20-deepen-001 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D20-deepen-001 |

## 可核验事实清单（D20-deepen-001）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 344/4095、Vref 3300 mV 换算约 277 mV；PWM 周期 1344 tick、占空比 444‰ 对应比较值 597（D20-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：过时工具/模型修订记录：ADC…（D20-deepen-001）

这是一页可以照着执行的「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

本页 revision-log-failure 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04 实战」补充… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 ADC oneshot 文档 核对并标注验证方式（D20-deepen-001）。

记录 D20-deepen-001 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04 实战」补充… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 revision-log-failure。

## 核心操作要点（D20-deepen-001）

1. **范围与完成定义。** 在「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。 记录 D20-deepen-001 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D20-deepen-001）。
2. **输入证据与上下文。** 为「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节/日期与本地仓库路径，再把 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 revision-log-failure，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 核验口径 D20-deepen-001：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 步骤记录 D20-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 通过标准（D20-deepen-001）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 反例记录（D20-deepen-001）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 边界记录（D20-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。 复查安排（D20-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）。

### 维护巡检与反模式记录（D20-deepen-001）

```python
# R04 维护/巡检脚本骨架（D20-deepen-001）
import json
RECORD = {
    "page": "d20-maintenance-antipatterns/r04-deepen-001-revision-log-failure.md",
    "verified_at": "2026-12-16",
    "applicable_version": "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节…",
    "source": "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html",
    "recheck_items": ["定价/许可", "API/命令", "链接状态", "示例可运行"],
    "owner": "docs-maintainer",
    "next_review": "2027-01-16"
}
print(json.dumps(RECORD, ensure_ascii=False))
```

| 易变项 | 常见过时表现 | 巡检动作 | 记录（D20-deepen-001） |
| --- | --- | --- | --- |
| 工具价格/额度 | 旧套餐或旧单价 | 回到官方定价页核对 | 记录 D20-deepen-001 |
| 模型/API | 弃用模型或旧参数 | 查官方 changelog 并跑样例 | 更新核验日期 |
| 链接/来源 | 404 或重定向 | 自动巡检+替换官方新地址 | 保留修订记录 |
| 整页套路 | 跨页复用同一段空话 | 补独有示例与反例 | 记录 D20-deepen-001 |

## 判定矩阵与证据：深化：过时工具/模型修订记录：ADC…（D20-deepen-001）

| 检查维度 | 「深化：过时工具/模型修订记录：ADC 采样校准 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D20-deepen-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D20-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D20-deepen-001） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D20-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D20-deepen-001 |

## 失败样例（D20-deepen-001）

1. **误区（D20-deepen-001）：** 在「深化：过时工具/模型修订记录：ADC 采样校准 R04…」中把「失败案例与反例复盘：围绕「过时工具/模型修订记录：ADC 采样校准 R04…」当口号，没有写成可执行验收标准（D20-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D20-deepen-001）：** 处理「深化：过时工具/模型修订记录：ADC 采样校准 R04…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D20-deepen-001）；**纠正：** 为 D20-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D20-deepen-001）：** 撰写「深化：过时工具/模型修订记录：ADC 采样校准 R04…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D20-deepen-001）；**纠正：** 回到 D20-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D20-deepen-001）：** 推进「深化：过时工具/模型修订记录：ADC 采样校准 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D20-deepen-001）；**纠正：** 对 D20-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D20-deepen-001）：** 交付「深化：过时工具/模型修订记录：ADC 采样校准 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D20-deepen-001）；**纠正：** 为 D20-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D20-deepen-001）

- [ ] 已写明「深化：过时工具/模型修订记录：ADC 采样校准 R04…」的范围、禁止项与完成定义（D20-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）

## 关联页面（D20-deepen-001）

- R04 基础页：[r04-001-revision-log.md](r04-001-revision-log.md)
- 同模块关联：[r04-deepen-005-feedback-loop-template.md](r04-deepen-005-feedback-loop-template.md)
- 跨模块阅读 D03：[r04-001-adc-sample-contract.md](../d03-spec-driven/r04-001-adc-sample-contract.md)（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D20-deepen-001）

以下来源用于「深化：过时工具/模型修订记录：ADC 采样校准 R04…」口径核对（记录 D20-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）（补充：见「深化：过时工具/模型修订记录：ADC 采样校准 R04 实战——失败案例与反例复盘」）
