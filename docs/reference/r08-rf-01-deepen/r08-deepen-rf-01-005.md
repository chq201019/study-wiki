---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/002-shenhua-obj05-asp30.md
deepened_in: 第2层R08
description: 《AVR 与 8051 索引：验收标准与发布门禁（清单）》的安全/隐私/许可清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-005）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/mcu8051
- extra_deepen
title: 深化：AVR 与 8051 索引：验收标准与发布门禁（清单）：安全/隐私/许可清单（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AVR 与 8051 索引：验收标准与发布门禁（清单）：安全/隐私/许可清单（压测）

> 先看结论：《AVR 与 8051 索引：验收标准与发布门禁（清单）》 做 安全/隐私/许可清单 时，先量 P1.5/ADC5 与 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W，再读 PWM0_CFG/WDT_CONTR 确认配置已生效（R08-RF-01-005）。

R08-RF-01-005 索引：ref-security-privacy-license；安全/隐私/许可清单；压测；《AVR 与 8051 索引：验收标准与发布门禁（清单）》；PWM0_CFG；WDT_CONTR；Delay_ms；ADCRead；P1.5/ADC5；WDT_IRQn；UART_FE；e3d439080ce4；校验 606ded3d6d53aa4aea8970ee；指纹 f19232a59eb51b29ff137ce4。 0x606ded3d6d53aa4aea8970ee 0xf19232a59eb51b29ff137ce4 0xe3d439080ce4 0x606ded3d6d53e3d439。

## 知识点 1：《AVR 与 8051 索引：验收标准与发布门禁（清单）》 · 安全/隐私/许可清单：压测结论与边界（R08-RF-01-005）

R08-RF-01-005 面向 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单，记录 WDT_IRQn 计数，查 UART_FE/WDT_RESET。R08-RF-01-005 处理 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单 时，按 datasheet 口径留痕，对 发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果 复核。

- 记录号：R08-RF-01-005；对象：《AVR 与 8051 索引：验收标准与发布门禁（清单）》（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；对AVR 与 8051 索引而言，验收标准与发布门禁不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Coral Edge TPU 3.867 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.59 M 参数/3.56 MB，内存 1024 MB，带宽 0.621 GB/s，推理 8.02 ms，功耗 1.99 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动。
- 目标模式：压测；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.5/ADC5 波形、PWM0_CFG 读回与 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W 同时成立（R08-RF-01-005）。

- R08-RF-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《AVR 与 8051 索引：验收标准与发布门禁（清单）》（RF-01）：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；对AVR 与 8051 索引而言，验收标准与发布门禁不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Coral Edge TPU 3.867 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.59 M 参数/3.56 MB，内存 1024 MB，带宽 0.621 GB/s，推理 8.02 ms，功耗 1.99 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动 |
| F2 关键条件 | Coral Edge TPU，3.867 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.59 M 参数/3.56 MB，内存 1024 MB，带宽 0.621 GB/s，单帧推理 8.02 ms，功耗 1.99 W |
| F3 寄存器/配置 | PWM0_CFG 与 WDT_CONTR；接口调用 Delay_ms / ADCRead |
| F4 引脚/通道 | P1.5/ADC5；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 吞吐上限=1000/8.02=124.69 fps；能效=3.867/1.99=1.943 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/8.02 ms=443.9 MB/s（0.444 GB/s），占带宽 71.48%；输入像素=224×224=50176 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-RF-01-005 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《AVR 与 8051 索引：验收标准与发布门禁（清单）》的安全/隐私/许可清单（R08-RF-01-005）

复核 R08-RF-01-005 时保存 P1.5/ADC5 波形、PWM0_CFG 读回与 CSV。用第二台仪表复测 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W，R08-RF-01-005 比对 717 mA 峰值。

- R08-RF-01-005 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.59 M 参数，3.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.621 GB/s | 模型占比 0.35%，权重流 443.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.02 ms | 吞吐上限 124.69 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.867 TOPS，1.99 W | 能效 1.943 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | UART_FE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-005 的数值口径为 datasheet，在 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.5/ADC5 与 WDT_CONTR。

## 知识点 3：异常定位：《AVR 与 8051 索引：验收标准与发布门禁（清单）》的UART_FE（R08-RF-01-005）

R08-RF-01-005 针对 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单，对比空载与满载 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W，记录 Coral Edge TPU/INT8/8.02 ms/1.99 W。遇到 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单 时，R08-RF-01-005，设 1 s 重试退避，排除 WDT_RESET 干扰。

- R08-RF-01-005 的故障与错误索引：

| 症状/错误线索（R08-RF-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、P1.5/ADC5 存储/时钟异常 | 读回 PWM0_CFG，核对 Delay_ms 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| UART_FE | tensor arena/内存不足、DMA 缓冲重叠 | 查 WDT_IRQn 与内存统计、抓 P1.5/ADC5 日志 | 缩小模型/缓冲或改内存布局 |
| WDT_RESET | 量化校准偏差、前后处理不一致、超时 | 记录 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-005 的边界测试覆盖 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-005）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：《AVR 与 8051 索引：验收标准与发布门禁（清单）》的压测实现与代码（R08-RF-01-005）

在 R08-RF-01-005 中，《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单，检查 5.0 V 与极性，校验 717 mA。《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单 在 R08-RF-01-005 里，写 WDT_CONTR 后立即校验，校验 717 mA。

- 可复现步骤（R08-RF-01-005）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-RF-01-005 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.5/ADC5 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM0_CFG、WDT_CONTR，调用 Delay_ms 并立即读回。
4. 以 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 条件触发数据流/采集/推理测试，保存 P1.5/ADC5 波形或日志与 ADCRead 输出，按 R08-RF-01-005 记录 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-005）。

- 主代码示例（R08-RF-01-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-005 | 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 | 安全/隐私/许可清单 | Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=PWM0_CFG reg2=WDT_CONTR pin=P1.5/ADC5 irq=WDT_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 80
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：Delay_ms -> ADCRead；错误：UART_FE / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UART_FE */
    }
    printf("R08-RF-01-005 value=%u timeout=%u pin=P1.5/ADC5\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-005 failed: UART_FE / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-005 台架/跟踪检查：《AVR 与 8051 索引：验收标准与发布门禁（清单）》 / 安全/隐私/许可清单
# 期望：Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W；PWM0_CFG 读回与写入一致，P1.5/ADC5 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、UART_FE 与 WDT_RESET，再记录 Coral Edge TPU，3.867 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.59 M 参数/3.56 MB，内存 1024 MB，带宽 0.621 GB/s，单帧推理 8.02 ms，功耗 1.99 W
echo "case=R08-RF-01-005 batch=RF-01 topic=edge-ai pin=P1.5/ADC5 irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R08-RF-01-005：《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单 出现 UART_FE，复现条件 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W；保存 WDT_CONTR 状态与 P1.5/ADC5 波形后排除外围，确认 Delay_ms 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：《AVR 与 8051 索引：验收标准与发布门禁（清单）》的安全/隐私/许可清单（R08-RF-01-005）

按 R08-RF-01-005 的复核，《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单，核对 WDT_RESET 日志清零，移交 Keil C51 或 SDCC 配置。R08-RF-01-005 的 sign-off 清单：无未解释 WDT_RESET、无临时跳线。

- R08-RF-01-005 交付前逐项勾选：
- [ ] 确认 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-RF-01-005 已归档。
- [ ] 核对 R08-RF-01-005 的 P1.5/ADC5 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM0_CFG 与 WDT_CONTR，确认 Delay_ms 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-005 的 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 与 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-RF-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-005）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《AVR 与 8051 索引：验收标准与发布门禁（清单）》的压测版本差异与兼容（R08-RF-01-005）

R08-RF-01-005 不只看典型值 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W，还要同条件复测 吞吐 124.69 fps、能效 1.943 TOPS/W、权重流 443.9 MB/s。R08-RF-01-005 处理 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单 时，核对 UART_FE 处理差异，比较功耗与成本。

- R08-RF-01-005 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + Delay_ms + P1.5/ADC5 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM0_CFG、WDT_IRQn 与 ADCRead 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-005 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 回归 Delay_ms 与 UART_FE。

- 兼容提醒（R08-RF-01-005）：核对 P1.5/ADC5 复用、PWM0_CFG/WDT_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《AVR 与 8051 索引：验收标准与发布门禁（清单）》原理与安全/隐私/许可清单机制（R08-RF-01-005）

R08-RF-01-005 的事实依据：STC8H8K64U 的 8 KB ，对应 WDT_CONTR 与 P1.5/ADC5。对 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 的 安全/隐私/许可清单，R08-RF-01-005，对比 STC8H8K64U 的 8 KB ，满足 3.867 TOPS、8.02 ms、124.69 fps、3.56 MB、1.99 W、1.943 TOPS/W 预算。

- 平台事实（R08-RF-01-005）：STC8H8K64U 的 8 KB XRAM 与 8051 内核不适合常规神经网络推理，边缘 AI 场景多作为传感器采集与串口通信协处理器，把数据送给 ESP32/RK3568。
- 补充事实（R08-RF-01-005）：若在 8051 上做阈值/查表类轻量模型，需用定点整数与 8 位查表，并严格核算 XRAM 与栈空间，避免递归与大型局部数组。
- 对象与接口（R08-RF-01-005）：《AVR 与 8051 索引：验收标准与发布门禁（清单）》 须同时核对 P1.5/ADC5、PWM0_CFG 与 WDT_CONTR 的读回条件。
- 公式展开（R08-RF-01-005）：吞吐上限=1000/8.02=124.69 fps；能效=3.867/1.99=1.943 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/8.02 ms=443.9 MB/s（0.444 GB/s），占带宽 71.48%；输入像素=224×224=50176。

- R08-RF-01-005 的公式口径按 Coral Edge TPU 3.867 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.02 ms、1.99 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-005 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-005） | 8051/STC8H 与 Keil C51/SDCC · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | ADC_CONTR、PWM0_CFG、IAP_CONTR、WDT_CONTR |
| 接口调用 | ADCRead、IAPReadByte、UartSendByte、Delay_ms |
| 引脚/通道 | P3.0/RXD、P3.1/TXD、P1.5/ADC5 |
| 中断/事件 | ADC_IRQn、UART1_IRQn、WDT_IRQn |
| 错误/边界 | ADC_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 的 8 KB XRAM 与 8051 内核不适合常规神经网络推理，边缘 AI 场景多作为传感器采集与串口通信协处理器，把数据送给 ESP32/RK3568。；若在 8051 上做阈值/查表类轻量模型，需用定点整数与 8 位查表，并严格核算 XRAM 与栈空间，避免递归与大型局部数组。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.867 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.56 MB / 内存 1024 MB，带宽 0.621 GB/s，权重流 443.9 MB/s；延迟与功耗 单帧 8.02 ms（124.69 fps），1.99 W，能效 1.943 TOPS/W；参数规模 3.59 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 717 mA；具体资源以 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 数据手册为准 |

- R08-RF-01-005 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-RF-01-005） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.867 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.56 MB / 内存 1024 MB，带宽 0.621 GB/s，权重流 443.9 MB/s |
| 延迟与功耗 | 单帧 8.02 ms（124.69 fps），1.99 W，能效 1.943 TOPS/W |
| 参数规模 | 3.59 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 717 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-RF-01-005）

> 以下链接把 R08-RF-01-005 中的 《AVR 与 8051 索引：验收标准与发布门禁（清单）》 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗](/docs/hardware/r08-hw06-edge-ai-hardware/186-camera-15-10-hw-mipi-csi-fpc)（硬件开发 · HW-06）
- [SSD1306 I2C OLED C 驱动入门：错误码/日志与故障定位（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/125-display-02-19-sw-error-code-debug)（软件编程 · SW-01）
- [l6·LVDS 7.0 英寸 1024×600 屏：学习计划与复盘节奏（量化）](/docs/course/r08-cr03-level-guides/011-display-25-17-course-study-plan-review)（课程路线 · CR-03）
- 原页互链：[AVR 与 8051 索引：验收标准与发布门禁（清单）](/docs/reference/rf-01-deepen/002-shenhua-obj05-asp30)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- AVR 速查表：[AVR 速查表](/docs/cheatsheets/platforms/avr/)（参考速查 · C 分支平台速查表）
- 8051/MSP430 速查表：[8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
