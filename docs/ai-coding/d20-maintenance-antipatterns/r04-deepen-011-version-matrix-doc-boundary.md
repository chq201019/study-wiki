---
title: "深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入"
description: "边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r04", "维护与误区", "深化", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d20-maintenance-antipatterns/r04-011-version-matrix-doc.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入

本页处理「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」中的具体环节——「边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC 采样与校准…」，所有建议都落到命令、表格、代码块或检查项上。 本页记录 D20-deepen-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：深化：版本矩阵与兼容表维护：ADC…（D20-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D20-deepen-011 |
| 主题焦点 | 边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-011 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D20-deepen-011 · 记录 D20-deepen-011 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D20-deepen-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D20-deepen-011 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D20-deepen-011） · 记录 D20-deepen-011 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D20-deepen-011 |

## 可核验事实清单（10 项）（D20-deepen-011）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1314/4095、Vref 3300 mV 换算约 1058 mV；PWM 周期 2314 tick、占空比 613‰ 对应比较值 1418（D20-deepen-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）

## 场景拆解与适用边界：深化：版本矩阵与兼容表维护：ADC…（D20-deepen-011）

本页从工程落地角度拆解「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」，把「边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。

若要把本页 version-matrix-doc-boundary 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D20-deepen-011）。

记录 D20-deepen-011 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 version-matrix-doc-boundary。

## 关键结论与口径（D20-deepen-011）

1. **范围与完成定义。** 在「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。 记录 D20-deepen-011 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D20-deepen-011）。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档 的官方章节与本地命令输出放在同一证据目录，按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的版本过滤；与 边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC… 无关的长日志先裁剪成带路径的索引。 本页输入标识 version-matrix-doc-boundary，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D20-deepen-011：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」时先把 边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04 实战」补充 ADC… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D20-deepen-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D20-deepen-011）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。 反例记录（D20-deepen-011）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。 边界记录（D20-deepen-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。 复查安排（D20-deepen-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）。

### 维护巡检与反模式记录（D20-deepen-011）

```python
# R04 维护/巡检脚本骨架（D20-deepen-011）
import json
RECORD = {
    "page": "d20-maintenance-antipatterns/r04-deepen-011-version-matrix-doc-boundary.md",
    "verified_at": "2026-12-16",
    "applicable_version": "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节…",
    "source": "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html",
    "recheck_items": ["定价/许可", "API/命令", "链接状态", "示例可运行"],
    "owner": "docs-maintainer",
    "next_review": "2027-01-16"
}
print(json.dumps(RECORD, ensure_ascii=False))
```

| 易变项 | 常见过时表现 | 巡检动作 | 记录（D20-deepen-011） |
| --- | --- | --- | --- |
| 工具价格/额度 | 旧套餐或旧单价 | 回到官方定价页核对 | 记录 D20-deepen-011 |
| 模型/API | 弃用模型或旧参数 | 查官方 changelog 并跑样例 | 更新核验日期 |
| 链接/来源 | 404 或重定向 | 自动巡检+替换官方新地址 | 保留修订记录 |
| 整页套路 | 跨页复用同一段空话 | 补独有示例与反例 | 记录 D20-deepen-011 |

## 检查维度对照：深化：版本矩阵与兼容表维护：ADC…（D20-deepen-011）

| 检查维度 | 「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D20-deepen-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D20-deepen-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D20-deepen-011） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D20-deepen-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D20-deepen-011 |

## 误区与纠正（D20-deepen-011）

1. **误区（D20-deepen-011）：** 在「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」中把「边界条件与故障注入：围绕「版本矩阵与兼容表维护：ADC 采样校准 R04…」当口号，没有写成可执行验收标准（D20-deepen-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D20-deepen-011）：** 处理「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D20-deepen-011）；**纠正：** 为 D20-deepen-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D20-deepen-011）：** 撰写「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D20-deepen-011）；**纠正：** 回到 D20-deepen-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D20-deepen-011）：** 推进「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D20-deepen-011）；**纠正：** 对 D20-deepen-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D20-deepen-011）：** 交付「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D20-deepen-011）；**纠正：** 为 D20-deepen-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D20-deepen-011）

- [ ] 已写明「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」的范围、禁止项与完成定义（D20-deepen-011）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）

## 深化与延伸（D20-deepen-011）

- R04 基础页：[r04-011-version-matrix-doc.md](r04-011-version-matrix-doc.md)
- 同模块关联：[r04-deepen-001-revision-log-failure.md](r04-deepen-001-revision-log-failure.md)
- 跨模块阅读 D03：[r04-001-adc-sample-contract.md](../d03-spec-driven/r04-001-adc-sample-contract.md)（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）

## 来源与核验日期（D20-deepen-011）

以下来源用于「深化：版本矩阵与兼容表维护：ADC 采样校准 R04…」口径核对（记录 D20-deepen-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-011）（补充：见「深化：版本矩阵与兼容表维护：ADC 采样校准 R04 实战——边界条件与故障注入」）
