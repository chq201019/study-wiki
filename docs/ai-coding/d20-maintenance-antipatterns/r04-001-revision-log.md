---
title: "过时工具/模型修订记录：ADC 采样校准 R04 实战"
description: "记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r04", "维护与误区", "新写", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 过时工具/模型修订记录：ADC 采样校准 R04 实战

「过时工具/模型修订记录：ADC 采样校准 R04 实战」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D20-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页事实锚点：过时工具/模型修订记录：ADC…（D20-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D20-new-001 |
| 主题焦点 | 记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D20-new-001 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D20-new-001 · 记录 D20-new-001 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D20-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D20-new-001 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D20-new-001） · 记录 D20-new-001 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D20-new-001 |

## 可核验事实清单（D20-new-001）

- **事实 1：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 2：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 3：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 4：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 5：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 6：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 7：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 8：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 331/4095、Vref 3300 mV 换算约 266 mV；PWM 周期 1331 tick、占空比 431‰ 对应比较值 574（D20-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）

## 场景拆解与适用边界：过时工具/模型修订记录：ADC…（D20-new-001）

本页从工程落地角度拆解「过时工具/模型修订记录：ADC 采样校准 R04 实战」，把「记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准（ESP32-S3…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。

记录 D20-new-001 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D20-new-001）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D20-new-001 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 331/4095、Vref 3300 mV → 266 mV；周期 1331 tick、占空比 431‰ → 比较值 574；531 mA 经 41 mΩ 检流 → 217 mV；输入 1231 token、输出 531 token 按 0.30/1.20 美元每百万 token 估算 $0.001007。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。

## 核心操作要点（D20-new-001）

1. **范围与完成定义。** 「过时工具/模型修订记录：ADC 采样校准 R04 实战」的第一项约束是写清目标与禁止项：只围绕 记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准（ESP32-S3… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D20-new-001 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D20-new-001）。
2. **输入证据与上下文。** 整理「过时工具/模型修订记录：ADC 采样校准 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…，按需层只给与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 revision-log，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「过时工具/模型修订记录：ADC 采样校准 R04 实战」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D20-new-001：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行「过时工具/模型修订记录：ADC 采样校准 R04 实战」时先把 记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准（ESP32-S3… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D20-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「过时工具/模型修订记录：ADC 采样校准 R04 实战」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D20-new-001）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。
6. **失败模式与纠偏。** 「过时工具/模型修订记录：ADC 采样校准 R04 实战」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D20-new-001）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。 边界记录（D20-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。 复查安排（D20-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）。

### 维护巡检与反模式记录（D20-new-001）

```python
# R04 维护/巡检脚本骨架（D20-new-001）
import json
RECORD = {
    "page": "d20-maintenance-antipatterns/r04-001-revision-log.md",
    "verified_at": "2026-12-16",
    "applicable_version": "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节…",
    "source": "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html",
    "recheck_items": ["定价/许可", "API/命令", "链接状态", "示例可运行"],
    "owner": "docs-maintainer",
    "next_review": "2027-01-16"
}
print(json.dumps(RECORD, ensure_ascii=False))
```

| 易变项 | 常见过时表现 | 巡检动作 | 记录（D20-new-001） |
| --- | --- | --- | --- |
| 工具价格/额度 | 旧套餐或旧单价 | 回到官方定价页核对 | 记录 D20-new-001 |
| 模型/API | 弃用模型或旧参数 | 查官方 changelog 并跑样例 | 更新核验日期 |
| 链接/来源 | 404 或重定向 | 自动巡检+替换官方新地址 | 保留修订记录 |
| 整页套路 | 跨页复用同一段空话 | 补独有示例与反例 | 记录 D20-new-001 |

## 判定矩阵与证据：过时工具/模型修订记录：ADC…（D20-new-001）

| 检查维度 | 「过时工具/模型修订记录：ADC 采样校准 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D20-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D20-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D20-new-001） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D20-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D20-new-001 |

## 误区与纠正（D20-new-001）

1. **误区（D20-new-001）：** 在「过时工具/模型修订记录：ADC 采样校准 R04 实战」中把「记录价格、许可、版本与 API 变更及修订日期；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D20-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D20-new-001）：** 处理「过时工具/模型修订记录：ADC 采样校准 R04 实战」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D20-new-001）；**纠正：** 为 D20-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D20-new-001）：** 撰写「过时工具/模型修订记录：ADC 采样校准 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D20-new-001）；**纠正：** 回到 D20-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D20-new-001）：** 推进「过时工具/模型修订记录：ADC 采样校准 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D20-new-001）；**纠正：** 对 D20-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D20-new-001）：** 交付「过时工具/模型修订记录：ADC 采样校准 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D20-new-001）；**纠正：** 为 D20-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D20-new-001）

- [ ] 已写明「过时工具/模型修订记录：ADC 采样校准 R04 实战」的范围、禁止项与完成定义（D20-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）

## 关联页面（D20-new-001）

- R04 配套深化页：[r04-deepen-001-revision-log-failure.md](r04-deepen-001-revision-log-failure.md)
- R04 原位补强原页：[pitfalls.mdx](../pitfalls.mdx)
- 同模块关联：[r04-002-deprecation-guide.md](r04-002-deprecation-guide.md)（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- 跨模块阅读 D03：[r04-001-adc-sample-contract.md](../d03-spec-driven/r04-001-adc-sample-contract.md)（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）

## 来源与核验日期（D20-new-001）

以下来源用于「过时工具/模型修订记录：ADC 采样校准 R04 实战」口径核对（记录 D20-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-001）（补充：见「过时工具/模型修订记录：ADC 采样校准 R04 实战」）
