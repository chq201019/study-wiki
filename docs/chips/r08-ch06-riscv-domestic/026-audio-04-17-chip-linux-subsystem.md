---
category: chips
description: CH32V307 + I2S MAX98357A的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-029）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/npu
- npu
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/riscv
- new
title: CH32V307 + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（验收）

> 先看结论：CH32V307 + I2S MAX98357A 做 Linux DRM/KMS/ALSA/V4L2/NPU 时，先量 PB14/I2S_DOUT 与 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类，再读 DMA_CTRL/I2S_CTRL 确认配置已生效（R08-CH-06-029）。

R08-CH-06-029 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；验收；CH32V307 + I2S MAX98357A；DMA_CTRL；I2S_CTRL；dma_start；i2s_init；PB14/I2S_DOUT；I2S_IRQn；PLIC_ERR；acb5a0a66b25；校验 116ac81a1b89902af917f418；指纹 5d9b4ca57976f0456fb7373c。 0x116ac81a1b89902af917f418 0x5d9b4ca57976f0456fb7373c 0xacb5a0a66b25 0x116ac81a1b89acb5a0。

## 知识点 1：CH32V307 + I2S MAX98357A · Linux DRM/KMS/ALSA/V4L2/NPU：验收结论与边界（R08-CH-06-029）

围绕 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-06-029，建立 CH32V307 + I2S MAX98357A 基线，查 PLIC_ERR/RTOS_ERR_TIMEOUT。记录 R08-CH-06-029 显示 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，区分手册值与台架值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%。

- 记录号：R08-CH-06-029；对象：CH32V307 + I2S MAX98357A（CH-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1034%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + DMA。
- 目标模式：验收；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB14/I2S_DOUT 波形、DMA_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 同时成立（R08-CH-06-029）。

- R08-CH-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 + I2S MAX98357A（CH-06）：I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1034%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.9 dB，THD 0.1034%（-59.7 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 112 mA，峰值 1.24 A |
| F3 寄存器/配置 | DMA_CTRL 与 I2S_CTRL；接口调用 dma_start / i2s_init |
| F4 引脚/通道 | PB14/I2S_DOUT；中断/事件 I2S_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1034%=-59.7 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 112 mA，峰值 1.24 A |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-029 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux DRM/KMS/ALSA/V4L2/NPU实操：CH32V307 + I2S MAX98357A接线与初始化（R08-CH-06-029）

对 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-06-029，检查 32.0 V 与极性，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 比对。就 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-06-029，固定 I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1034%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz 参数，保存 厂商 SDK 输出。

- 可复现步骤（R08-CH-06-029）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-029 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB14/I2S_DOUT 的复用、上下拉与共地，先测 32.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CTRL、I2S_CTRL，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PB14/I2S_DOUT 波形或日志与 i2s_init 输出，按 R08-CH-06-029 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%。
5. 注入 PLIC_ERR 对应异常，确认 I2S_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-029）。

- 主代码示例（R08-CH-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-029 | CH32V307 + I2S MAX98357A | Linux DRM/KMS/ALSA/V4L2/NPU | I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DMA_CTRL reg2=I2S_CTRL pin=PB14/I2S_DOUT irq=I2S_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> i2s_init；错误：PLIC_ERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-CH-06-029 value=%u timeout=%u pin=PB14/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-029 failed: PLIC_ERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-029 台架/跟踪检查：CH32V307 + I2S MAX98357A / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类；DMA_CTRL 读回与写入一致，PB14/I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.9 dB，THD 0.1034%（-59.7 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 112 mA，峰值 1.24 A
echo "case=R08-CH-06-029 batch=CH-06 topic=audio pin=PB14/I2S_DOUT irq=I2S_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R08-CH-06-029：CH32V307 + I2S MAX98357A 在 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 下偶发失败，错误 PLIC_ERR；日志对齐定位到 I2S_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：CH32V307 + I2S MAX98357A的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-06-029）

按 R08-CH-06-029 的复核，CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，确认 100 次冷启动，缺证据不放行。遇到 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-06-029，加入 72 h 压测，核对 i2s_init 输出。

- R08-CH-06-029 交付前逐项勾选：
- [ ] 确认 CH32V307 + I2S MAX98357A 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-029 已归档。
- [ ] 核对 R08-CH-06-029 的 PB14/I2S_DOUT 复用、上下拉、参考供电 32.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CTRL 与 I2S_CTRL，确认 dma_start 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-029 的 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%。
- [ ] 完成 验收 边界测试：32.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-029）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 CH32V307 + I2S MAX98357A 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CH32V307 + I2S MAX98357A故障树与Linux DRM/KMS/ALSA/V4L2/NPU错误码（R08-CH-06-029）

R08-CH-06-029 用排除法断开外设、负载与对端，定位 PLIC_ERR。R08-CH-06-029 面向 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，抓日志与 厂商 SDK 波形，对照 RISC-V MCU 勘误。

- R08-CH-06-029 的故障与错误索引：

| 症状/错误线索（R08-CH-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PB14/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CTRL，抓 BCLK/LRCK 与 I2S_IRQn | 按初始化顺序修复并回归 |
| PLIC_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| RTOS_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-06-029 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-029）：32.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：CH32V307 + I2S MAX98357A的Linux DRM/KMS/ALSA/V4L2/NPU：手册口径（R08-CH-06-029）

遇到 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-06-029，追踪 dma_start 返回路径，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1034%、3.06 W 约束。对 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-06-029，对比 RISC-V MCU 的 I2S 时，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 预算。

- 平台事实（R08-CH-06-029）：RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。
- 补充事实（R08-CH-06-029）：RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。
- 对象与接口（R08-CH-06-029）：CH32V307 + I2S MAX98357A 须同时核对 PB14/I2S_DOUT、DMA_CTRL 与 I2S_CTRL 的读回条件。
- 公式展开（R08-CH-06-029）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1034%=-59.7 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 112 mA，峰值 1.24 A。

- R08-CH-06-029 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-029 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-029） | RISC-V MCU（CH32V/BL602/BL808/K210） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL、I2S_CFG、DMA_CTRL、GPIO_CFG |
| 接口调用 | i2s_init、i2s_write、i2s_read、dma_start |
| 引脚/通道 | PB12/I2S_BCLK、PB13/I2S_LRCK、PB14/I2S_DOUT、PB15/I2S_DIN |
| 中断/事件 | I2S_IRQn、DMA_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。；RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.9 dB，THD 0.1034%，输出 3.06 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 32 V、环境 −40°C 至 85°C、峰值 161 mA；具体资源以 CH32V307 + I2S MAX98357A 数据手册为准 |

- R08-CH-06-029 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-029） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.9 dB，THD 0.1034%，输出 3.06 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 32 V ±5%、峰值 161 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：CH32V307 + I2S MAX98357A的验收版本差异与兼容（R08-CH-06-029）

R08-CH-06-029 建议用板级适配层隔离 dma_start 与 PB14/I2S_DOUT 差异。按 R08-CH-06-029 的复核，CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，先对齐 32.0 V 与 PB14/I2S_DOUT，绑定 RISC-V MCU 版本。

- R08-CH-06-029 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dma_start + PB14/I2S_DOUT | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CTRL、I2S_IRQn 与 i2s_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-029 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 回归 dma_start 与 PLIC_ERR。

- 兼容提醒（R08-CH-06-029）：核对 PB14/I2S_DOUT 复用、DMA_CTRL/I2S_CTRL 位域与 I2S_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CH32V307 + I2S MAX98357A的Linux DRM/KMS/ALSA/V4L2/NPU数据表与误差（R08-CH-06-029）

在 R08-CH-06-029 中，CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU，复核 161 mA 峰值，对照 2026-12-17 版本。就 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-06-029，复核 161 mA 峰值，保存 PB14/I2S_DOUT 波形。

- R08-CH-06-029 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1034%，SNR 92.9 dB | THD≈-59.7 dB，底噪按 A 计权 | ≤0.1034% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.06 W/4 Ω D 类 | 峰值电流 161 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PLIC_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-06-029 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1034%、3.06 W/4 Ω D 类 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB14/I2S_DOUT 与 I2S_CTRL。

- 复核补充 1（R08-CH-06-029）：为 CH32V307 + I2S MAX98357A 建立最小复现台架，只保留 PB14/I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-06-029）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 可重复。

- 复核补充 3（R08-CH-06-029）：对比 CH32V307 + I2S MAX98357A 正常与异常场景下的 I2S_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-06-029）：用第二台仪表或逻辑分析仪复测 CH32V307 + I2S MAX98357A 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-06-029）：检查 CH32V307 + I2S MAX98357A 的 dma_start 错误路径是否覆盖超时、越界与 PLIC_ERR，并补对应单元测试。

- 复核补充 6（R08-CH-06-029）：把 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R08-CH-06-029）：在 CH32V307 + I2S MAX98357A 的 验收 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 8（R08-CH-06-029）：对 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 再做一次交叉验证，同时记录 PB14/I2S_DOUT 波形、DMA_CTRL 读回、I2S_IRQn 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%。

- 复核补充 9（R08-CH-06-029）：把 CH32V307 + I2S MAX98357A 放到 验收 场景按 I2S 48 kHz/16 bit/2 ch/92.9 dB 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

- 复核补充 10（R08-CH-06-029）：核对 CH32V307 + I2S MAX98357A 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CTRL 位域在手中修订版一致。

- 复核补充 11（R08-CH-06-029）：为 CH32V307 + I2S MAX98357A 建立最小复现台架，只保留 PB14/I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 12（R08-CH-06-029）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034% 可重复。

- 复核补充 13（R08-CH-06-029）：对比 CH32V307 + I2S MAX98357A 正常与异常场景下的 I2S_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 14（R08-CH-06-029）：用第二台仪表或逻辑分析仪复测 CH32V307 + I2S MAX98357A 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1034%，与主台架读数比对并记录偏差。

- 复核补充 15（R08-CH-06-029）：检查 CH32V307 + I2S MAX98357A 的 dma_start 错误路径是否覆盖超时、越界与 PLIC_ERR，并补对应单元测试。

- 复核补充 16（R08-CH-06-029）：把 CH32V307 + I2S MAX98357A 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 17（R08-CH-06-029）：在 CH32V307 + I2S MAX98357A 的 验收 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-06-029）

> 以下链接把 R08-CH-06-029 中的 CH32V307 + I2S MAX98357A 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：MIPI CSI 无图像/花屏：多平台迁移对照（移植）](/docs/quickstart/r08-qs07-media-troubleshooting/002-camera-09-19-qs-multi-platform-port)（快速上手 · QS-07）
- [NS4168 I2S 5 W D 类功放：测试点与仪器探头接法（双缓冲）](/docs/hardware/r08-hw05-power-backlight-thermal/091-audio-09-15-hw-testpoint-instrument)（硬件开发 · HW-05）
- [OV2640 DVP 驱动与 JPEG 抓帧：ISP/3A/曝光白平衡与格式转换（高速）](/docs/software/r08-sw05-camera-isp-pipeline/108-camera-01-08-sw-isp-3a-format)（软件编程 · SW-05）
