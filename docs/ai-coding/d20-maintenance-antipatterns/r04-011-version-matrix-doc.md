---
title: "版本矩阵与兼容表维护：ADC 采样校准 R04 实战"
description: "集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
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

# 版本矩阵与兼容表维护：ADC 采样校准 R04 实战

把「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D20-new-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：版本矩阵与兼容表维护：ADC…（D20-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D20-new-011 |
| 主题焦点 | 集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D20-new-011 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D20-new-011 · 记录 D20-new-011 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D20-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D20-new-011 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D20-new-011） · 记录 D20-new-011 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D20-new-011 |

## 数据与来源事实（D20-new-011）

- **事实 1：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 2：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 3：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 4：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 5：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 6：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 7：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 8：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1301/4095、Vref 3300 mV 换算约 1048 mV；PWM 周期 2301 tick、占空比 600‰ 对应比较值 1381（D20-new-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）

## 场景拆解与适用边界：版本矩阵与兼容表维护：ADC…（D20-new-011）

本页处理「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」中的具体环节——「集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3…」，所有建议都落到命令、表格、代码块或检查项上。

若要把本页 version-matrix-doc 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D20-new-011）。

记录 D20-new-011 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 version-matrix-doc。

## 方法要点（8 条）（D20-new-011）

1. **范围与完成定义。** 「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」的第一项约束是写清目标与禁止项：只围绕 集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D20-new-011 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D20-new-011）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。 本页输入标识 version-matrix-doc，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」涉及的核心事实包括 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D20-new-011：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D20-new-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。 通过标准（D20-new-011）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。 反例记录（D20-new-011）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。 边界记录（D20-new-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」的适用边界、集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准（ESP32-S3… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D20-new-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）。

### 维护巡检与反模式记录（D20-new-011）

```python
# R04 维护/巡检脚本骨架（D20-new-011）
import json
RECORD = {
    "page": "d20-maintenance-antipatterns/r04-011-version-matrix-doc.md",
    "verified_at": "2026-12-16",
    "applicable_version": "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节…",
    "source": "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html",
    "recheck_items": ["定价/许可", "API/命令", "链接状态", "示例可运行"],
    "owner": "docs-maintainer",
    "next_review": "2027-01-16"
}
print(json.dumps(RECORD, ensure_ascii=False))
```

| 易变项 | 常见过时表现 | 巡检动作 | 记录（D20-new-011） |
| --- | --- | --- | --- |
| 工具价格/额度 | 旧套餐或旧单价 | 回到官方定价页核对 | 记录 D20-new-011 |
| 模型/API | 弃用模型或旧参数 | 查官方 changelog 并跑样例 | 更新核验日期 |
| 链接/来源 | 404 或重定向 | 自动巡检+替换官方新地址 | 保留修订记录 |
| 整页套路 | 跨页复用同一段空话 | 补独有示例与反例 | 记录 D20-new-011 |

## 风险与证据矩阵：版本矩阵与兼容表维护：ADC…（D20-new-011）

| 检查维度 | 「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D20-new-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D20-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D20-new-011） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D20-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D20-new-011 |

## 常见误区（D20-new-011）

1. **误区（D20-new-011）：** 在「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」中把「集中维护工具/模型/SDK 版本与页面适用范围；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D20-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D20-new-011）：** 处理「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D20-new-011）；**纠正：** 为 D20-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D20-new-011）：** 撰写「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D20-new-011）；**纠正：** 回到 D20-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D20-new-011）：** 推进「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D20-new-011）；**纠正：** 对 D20-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D20-new-011）：** 交付「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D20-new-011）；**纠正：** 为 D20-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D20-new-011）

- [ ] 已写明「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」的范围、禁止项与完成定义（D20-new-011）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）

## 关联阅读（D20-new-011）

- R04 配套深化页：[r04-deepen-011-version-matrix-doc-boundary.md](r04-deepen-011-version-matrix-doc-boundary.md)
- 同模块关联：[r04-009-maintainer-rotation.md](r04-009-maintainer-rotation.md)（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- 跨模块阅读 D03：[r04-001-adc-sample-contract.md](../d03-spec-driven/r04-001-adc-sample-contract.md)（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）

## 来源与核验日期（D20-new-011）

以下来源用于「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」口径核对（记录 D20-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-011）（补充：见「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」）
