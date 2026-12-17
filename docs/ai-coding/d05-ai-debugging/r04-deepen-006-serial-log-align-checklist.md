---
title: "深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r04", "AI 辅助调试", "深化", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d05-ai-debugging/r04-006-serial-log-align.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁

本页从工程落地角度拆解「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」，把「检查清单与验收门禁：围绕「串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战」补充 ADC…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。 本页记录 D05-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：串口日志时间戳对齐与裁剪…（D05-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D05-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-006 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D05-deepen-006 · 记录 D05-deepen-006 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D05-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-006 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D05-deepen-006） · 记录 D05-deepen-006 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-deepen-006 |

## 事实与参数记录（D05-deepen-006）

- **事实 1：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 2：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 3：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 4：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 5：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 6：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 7：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 8：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1544/4095、Vref 3300 mV 换算约 1244 mV；PWM 周期 2640 tick、占空比 133‰ 对应比较值 351（D05-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：串口日志时间戳对齐与裁剪…（D05-deepen-006）

这是一页可以照着执行的「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

从风险控制看，VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。

对 serial-log-align-checklist 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D05-deepen-006）。

## 操作要点（8 条）（D05-deepen-006）

1. **范围与完成定义。** 面向「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」，先签任务卡再动手：完成条件为 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准 的规格、实现、测试与验收证据（D05-deepen-006） 无关的文件、配置与依赖。 记录 D05-deepen-006 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D05-deepen-006）。
2. **输入证据与上下文。** 整理「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…，按需层只给与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 serial-log-align-checklist，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…），再引用 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 核验口径 D05-deepen-006：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 落地「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D05-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」的通过标准不是“能跑”，而是 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D05-deepen-006）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 反例记录（D05-deepen-006）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 边界记录（D05-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 复查安排（D05-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）。

### 调试最小闭环与假设记录（D05-deepen-006）

```bash
# R04 调试最小闭环（D05-deepen-006）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-006.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-006.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-006.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-06 | 最可能是 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-006） |
| H2-06 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-006 |
| H3-06 | ADC 采样与校准 供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 记录与判定表：深化：串口日志时间戳对齐与裁剪…（D05-deepen-006）

| 检查维度 | 「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-006） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D05-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-006 |

## 常见误区（D05-deepen-006）

1. **误区（D05-deepen-006）：** 在「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」中把「检查清单与验收门禁：围绕「串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」当口号，没有写成可执行验收标准（D05-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D05-deepen-006）：** 处理「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D05-deepen-006）；**纠正：** 为 D05-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-006）：** 撰写「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D05-deepen-006）；**纠正：** 回到 D05-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-006）：** 推进「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-006）；**纠正：** 对 D05-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-006）：** 交付「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-006）；**纠正：** 为 D05-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D05-deepen-006）

- [ ] 已写明「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」的范围、禁止项与完成定义（D05-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 相关条目（D05-deepen-006）

- R04 基础页：[r04-006-serial-log-align.md](r04-006-serial-log-align.md)
- 同模块关联：[r04-deepen-005-hypothesis-single-var-template.md](r04-deepen-005-hypothesis-single-var-template.md)（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D05-deepen-006）

以下来源用于「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04…」口径核对（记录 D05-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-006）（补充：见「深化：串口日志时间戳对齐与裁剪：ADC 采样校准 R04 实战——检查清单与验收门禁」）
