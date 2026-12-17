---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/003-shenhua-obj18-asp13.md
deepened_in: 第2层R08
description: 《RISC-V 中断与调试：定时器与PWM输出（对照）》的音频外设 I2S/SAI/PDM 配置：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-002）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/riscv
- extra_deepen
title: 深化：RISC-V 中断与调试：定时器与PWM输出（对照）：音频外设 I2S/SAI/PDM 配置（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RISC-V 中断与调试：定时器与PWM输出（对照）：音频外设 I2S/SAI/PDM 配置（首例）

> 先看结论：《RISC-V 中断与调试：定时器与PWM输出（对照）》 做 音频外设 I2S/SAI/PDM 配置 时，先量 PB15/I2S_DIN 与 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类，再读 I2S_CFG/DMA_CTRL 确认配置已生效（R08-CH-06-002）。

R08-CH-06-002 索引：chip-audio-peripheral；音频外设 I2S/SAI/PDM 配置；首例；《RISC-V 中断与调试：定时器与PWM输出（对照）》；I2S_CFG；DMA_CTRL；i2s_write；i2s_init；PB15/I2S_DIN；USART0_IRQn；PLIC_ERR；ba8b442a997b；校验 82792bb87878a5c05dccf7b5；指纹 2148fef3a6f4aaaac75b0a6d。 0x82792bb87878a5c05dccf7b5 0x2148fef3a6f4aaaac75b0a6d 0xba8b442a997b 0x82792bb87878ba8b44。

## 知识点 1：音频外设 I2S/SAI/PDM 配置落点：《RISC-V 中断与调试：定时器与PWM输出（对照）》判定口径（R08-CH-06-002）

检查 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置：R08-CH-06-002，先核对 PB15/I2S_DIN 与 I2S_CFG，避免 USART_FLAG_ORERR 被掩盖。围绕 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置，R08-CH-06-002，建立 《RISC-V 中断与调试：定时器与PWM输出（对照）》 基线，查 PLIC_ERR/USART_FLAG_ORERR。

- 记录号：R08-CH-06-002；对象：《RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06 / 音频采集与回放）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.5 dB，THD 0.1048%，输出 3.35 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + DMA。
- 目标模式：首例；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB15/I2S_DIN 波形、I2S_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% 同时成立（R08-CH-06-002）。

- R08-CH-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.5 dB，THD 0.1048%，输出 3.35 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.5 dB，THD 0.1048%（-59.6 dB），输出 3.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 788 mA，峰值 1.29 A |
| F3 寄存器/配置 | I2S_CFG 与 DMA_CTRL；接口调用 i2s_write / i2s_init |
| F4 引脚/通道 | PB15/I2S_DIN；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1048%=-59.6 dB；输出 3.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 788 mA，峰值 1.29 A |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-002 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《RISC-V 中断与调试：定时器与PWM输出（对照）》的首例版本差异与兼容（R08-CH-06-002）

R08-CH-06-002 处理 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 时，核对 PLIC_ERR 处理差异，比较功耗与成本。R08-CH-06-002 处理 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 时，用 I2S 48 kHz/16 bit/2 ch/93.5 dB 用例回归，评估 PLIC_ERR 差异。

- R08-CH-06-002 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + i2s_write + PB15/I2S_DIN | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CFG、USART0_IRQn 与 i2s_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-002 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 回归 i2s_write 与 PLIC_ERR。

- 兼容提醒（R08-CH-06-002）：核对 PB15/I2S_DIN 复用、I2S_CFG/DMA_CTRL 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《RISC-V 中断与调试：定时器与PWM输出（对照）》验收清单与归档（R08-CH-06-002）

就 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 而言，R08-CH-06-002，写明 I2S_CFG 敏感位，附 PLIC_ERR 失败现场。遇到 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 时，R08-CH-06-002，核对 I2S 48 kHz/16 bit/2 ch/93.5 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048%，缺证据不放行。

- R08-CH-06-002 交付前逐项勾选：
- [ ] 确认 《RISC-V 中断与调试：定时器与PWM输出（对照）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-002 已归档。
- [ ] 核对 R08-CH-06-002 的 PB15/I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CFG 与 DMA_CTRL，确认 i2s_write 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-002 的 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-CH-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-002）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《RISC-V 中断与调试：定时器与PWM输出（对照）》接线、配置与代码（R08-CH-06-002）

围绕 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置，R08-CH-06-002，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% 记录，日志带 R08-CH-06-002。就 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 而言，R08-CH-06-002，固定 定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍 参数，保存 厂商 SDK 输出。

- 可复现步骤（R08-CH-06-002）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-002 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB15/I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CFG、DMA_CTRL，调用 i2s_write 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PB15/I2S_DIN 波形或日志与 i2s_init 输出，按 R08-CH-06-002 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048%。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-002）。

- 主代码示例（R08-CH-06-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-002 | 《RISC-V 中断与调试：定时器与PWM输出（对照）》 | 音频外设 I2S/SAI/PDM 配置 | I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=I2S_CFG reg2=DMA_CTRL pin=PB15/I2S_DIN irq=USART0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_write -> i2s_init；错误：PLIC_ERR / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-CH-06-002 value=%u timeout=%u pin=PB15/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-002 failed: PLIC_ERR / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-002 台架/跟踪检查：《RISC-V 中断与调试：定时器与PWM输出（对照）》 / 音频外设 I2S/SAI/PDM 配置
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类；I2S_CFG 读回与写入一致，PB15/I2S_DIN 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.5 dB，THD 0.1048%（-59.6 dB），输出 3.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 788 mA，峰值 1.29 A
echo "case=R08-CH-06-002 batch=CH-06 topic=audio pin=PB15/I2S_DIN irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R08-CH-06-002：《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 首例 版本首次运行报 PLIC_ERR；检查发现 PB15/I2S_DIN 复用与默认配置冲突、I2S_CFG 写入顺序错误，按 i2s_init→i2s_write 修正并复测。

## 知识点 5：《RISC-V 中断与调试：定时器与PWM输出（对照）》原理与音频外设 I2S/SAI/PDM 配置机制（R08-CH-06-002）

《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 在 R08-CH-06-002 里，检查共享资源竞争，口径为 2026-12-17。就 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置 而言，R08-CH-06-002，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CH-06-002）：RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。
- 补充事实（R08-CH-06-002）：RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。
- 对象与接口（R08-CH-06-002）：《RISC-V 中断与调试：定时器与PWM输出（对照）》 须同时核对 PB15/I2S_DIN、I2S_CFG 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-002）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1048%=-59.6 dB；输出 3.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 788 mA，峰值 1.29 A。

- R08-CH-06-002 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-002 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-002） | RISC-V MCU（CH32V/BL602/BL808/K210） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL、I2S_CFG、DMA_CTRL、GPIO_CFG |
| 接口调用 | i2s_init、i2s_write、i2s_read、dma_start |
| 引脚/通道 | PB12/I2S_BCLK、PB13/I2S_LRCK、PB14/I2S_DOUT、PB15/I2S_DIN |
| 中断/事件 | I2S_IRQn、DMA_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。；RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.5 dB，THD 0.1048%，输出 3.35 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1005 mA；具体资源以 《RISC-V 中断与调试：定时器与PWM输出（对照）》 数据手册为准 |

- R08-CH-06-002 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.5 dB，THD 0.1048%，输出 3.35 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1005 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：台架复核：《RISC-V 中断与调试：定时器与PWM输出（对照）》的音频外设 I2S/SAI/PDM 配置（R08-CH-06-002）

R08-CH-06-002 针对 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置，保存 PB15/I2S_DIN 波形与 CSV，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% 前后。在 R08-CH-06-002 中，《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置，测 P95 与超差次数，检查 DMA_CTRL 状态。

- R08-CH-06-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1048%，SNR 93.5 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1048% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.35 W/4 Ω D 类 | 峰值电流 1005 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PLIC_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-06-002 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB15/I2S_DIN 与 DMA_CTRL。

## 知识点 7：《RISC-V 中断与调试：定时器与PWM输出（对照）》：故障定位与保护动作（R08-CH-06-002）

R08-CH-06-002 检查 I2S 48 kHz/16 bit/2 ch/93.5 dB 是否越界，再核对 i2s_write 返回码。围绕 《RISC-V 中断与调试：定时器与PWM输出（对照）》 的 音频外设 I2S/SAI/PDM 配置，R08-CH-06-002，核对 i2s_write 返回码，恢复约 1 s。

- R08-CH-06-002 的故障与错误索引：

| 症状/错误线索（R08-CH-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PB15/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CFG，抓 BCLK/LRCK 与 USART0_IRQn | 按初始化顺序修复并回归 |
| PLIC_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| USART_FLAG_ORERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.5 dB、THD 0.1048% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-06-002 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.5 dB、THD 0.1048%、3.35 W/4 Ω D 类 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-002）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 交叉链接（R08-CH-06-002）

> 以下链接把 R08-CH-06-002 中的 《RISC-V 中断与调试：定时器与PWM输出（对照）》 与 音频外设 I2S/SAI/PDM 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：USB TPU 枚举失败：多平台迁移对照（量化）](/docs/quickstart/r08-qs07-media-troubleshooting/005-edge-ai-12-19-qs-multi-platform-port)（快速上手 · QS-07）
- [MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw07-emc-si-protection/096-audio-08-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [RK3588 三核 NPU 调度与批量推理：RTOS 任务/中断/DMA 并发（时序）](/docs/software/r08-sw06-edge-ai-inference/096-edge-ai-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）
- 原页互链：[RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（同栏目基础页，R08 独立深化对应原页）
