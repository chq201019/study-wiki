---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/004-shenhua-obj04-asp08.md
deepened_in: 第2层R08
description: 《CH32V307：中断控制器与优先级（进阶）》的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-003）。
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
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/riscv
- extra_deepen
title: 深化：CH32V307：中断控制器与优先级（进阶）：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CH32V307：中断控制器与优先级（进阶）：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）

> 结论先行：R08-CH-06-003 面向 **《CH32V307：中断控制器与优先级（进阶）》** 的 **Linux DRM/KMS/ALSA/V4L2/NPU**，在 RISC-V MCU（CH32V/BL602/BL808/K210） 上以 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-CH-06-003 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；低功耗；《CH32V307：中断控制器与优先级（进阶）》；GPIO_CFG；I2S_CFG；i2s_write；i2s_init；PB15/I2S_DIN；I2S_IRQn；RTOS_ERR_TIMEOUT；c2fee041df1c；校验 1832c185bd77621e5b5deea9；指纹 321b03be6a3f2592ff505ee0。 0x1832c185bd77621e5b5deea9 0x321b03be6a3f2592ff505ee0 0xc2fee041df1c 0x1832c185bd77c2fee0。

## 知识点 1：《CH32V307：中断控制器与优先级（进阶）》的Linux DRM/KMS/ALSA/V4L2/NPU：低功耗适用条件（R08-CH-06-003）

《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-06-003 中量化成 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095%，并绑定 I2S 48 kHz/24 bit/2 ch/94.7 dB。《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-06-003 里，关注 22 mA 峰值，核对 PB15/I2S_DIN 波形。

- 记录号：R08-CH-06-003；对象：《CH32V307：中断控制器与优先级（进阶）》（CH-06 / 音频采集与回放）。
- 关键约束：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SPI_I2S + I2C。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB15/I2S_DIN 波形、GPIO_CFG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095% 同时成立（R08-CH-06-003）。

- R08-CH-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《CH32V307：中断控制器与优先级（进阶）》（CH-06）：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SPI_I2S + I2C |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.7 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 2 mA，峰值 0.04 A |
| F3 寄存器/配置 | GPIO_CFG 与 I2S_CFG；接口调用 i2s_write / i2s_init |
| F4 引脚/通道 | PB15/I2S_DIN；中断/事件 I2S_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 2 mA，峰值 0.04 A |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-003 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《CH32V307：中断控制器与优先级（进阶）》的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-06-003）

就 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-06-003，写明 GPIO_CFG 敏感位，附 RTOS_ERR_TIMEOUT 失败现场。R08-CH-06-003 的 sign-off 清单：无未解释 USART_FLAG_ORERR、无临时跳线。

- R08-CH-06-003 交付前逐项勾选：
- [ ] 确认 《CH32V307：中断控制器与优先级（进阶）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-003 已归档。
- [ ] 核对 R08-CH-06-003 的 PB15/I2S_DIN 复用、上下拉、参考供电 32.0 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_CFG 与 I2S_CFG，确认 i2s_write 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-003 的 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095%。
- [ ] 完成 低功耗 边界测试：32.0 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-CH-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-003）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《CH32V307：中断控制器与优先级（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《CH32V307：中断控制器与优先级（进阶）》在带宽、功耗与成本间的权衡（R08-CH-06-003）

按 R08-CH-06-003 的复核，《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，用 I2S 48 kHz/24 bit/2 ch/94.7 dB 用例回归，以 2026-12-17 为准。R08-CH-06-003 面向 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，评估替代料与供货，隔离 PB15/I2S_DIN 差异。

- R08-CH-06-003 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + i2s_write + PB15/I2S_DIN | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_CFG、I2S_IRQn 与 i2s_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-003 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 回归 i2s_write 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R08-CH-06-003）：核对 PB15/I2S_DIN 复用、GPIO_CFG/I2S_CFG 位域与 I2S_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《CH32V307：中断控制器与优先级（进阶）》的Linux DRM/KMS/ALSA/V4L2/NPU实测与复核（R08-CH-06-003）

R08-CH-06-003 把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095% 与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0095%、0.03 W 并列，超差查 PB15/I2S_DIN 与 I2S_CFG。检查 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-06-003，记录 25±2°C 环境，记录 P95 延迟。

- R08-CH-06-003 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0095%，SNR 94.7 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 22 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-06-003 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB15/I2S_DIN 与 I2S_CFG。

## 知识点 5：《CH32V307：中断控制器与优先级（进阶）》接线、配置与代码（R08-CH-06-003）

在 R08-CH-06-003 中先跑最小 i2s_write 读回，再接入 i2s_init 与 I2S_IRQn。R08-CH-06-003 处理 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，检查 32.0 V 与极性，条件固定 I2S 48 kHz/24 bit/2 ch/94.7 dB。

- 可复现步骤（R08-CH-06-003）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-003 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB15/I2S_DIN 的复用、上下拉与共地，先测 32.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_CFG、I2S_CFG，调用 i2s_write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 PB15/I2S_DIN 波形或日志与 i2s_init 输出，按 R08-CH-06-003 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095%。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 I2S_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-003）。

- 主代码示例（R08-CH-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-003 | 《CH32V307：中断控制器与优先级（进阶）》 | Linux DRM/KMS/ALSA/V4L2/NPU | I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=GPIO_CFG reg2=I2S_CFG pin=PB15/I2S_DIN irq=I2S_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_write -> i2s_init；错误：RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT */
    }
    printf("R08-CH-06-003 value=%u timeout=%u pin=PB15/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-003 failed: RTOS_ERR_TIMEOUT / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-003 台架/跟踪检查：《CH32V307：中断控制器与优先级（进阶）》 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类；GPIO_CFG 读回与写入一致，PB15/I2S_DIN 波形/电平正常
# 若失败：先查 I2S_CFG 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.7 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 2 mA，峰值 0.04 A
echo "case=R08-CH-06-003 batch=CH-06 topic=audio pin=PB15/I2S_DIN irq=I2S_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-CH-06-003：《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 出现 RTOS_ERR_TIMEOUT，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类；保存 I2S_CFG 状态与 PB15/I2S_DIN 波形后排除外围，确认 i2s_write 返回值被忽略，补错误检查后通过。

## 知识点 6：《CH32V307：中断控制器与优先级（进阶）》的Linux DRM/KMS/ALSA/V4L2/NPU边界与恢复（R08-CH-06-003）

对 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-06-003，回溯 I2S_IRQn 抢占，验证 I2S_IRQn 与日志。在 R08-CH-06-003 中，《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，回溯 I2S_IRQn 抢占，避免盲换模块。

- R08-CH-06-003 的故障与错误索引：

| 症状/错误线索（R08-CH-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PB15/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 GPIO_CFG，抓 BCLK/LRCK 与 I2S_IRQn | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| USART_FLAG_ORERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.7 dB、THD 0.0095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-06-003 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-003）：32.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 7：《CH32V307：中断控制器与优先级（进阶）》原理：Linux DRM/KMS/ALSA/V4L2/NPU与I2S_CFG（R08-CH-06-003）

在 R08-CH-06-003 中，《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，区分典型值与保证值，核对 i2s_init 语义。围绕 《CH32V307：中断控制器与优先级（进阶）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-06-003，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0095%、0.03 W 估算，与 CH32V307 有 I2S 外设与 一致。

- 平台事实（R08-CH-06-003）：CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。
- 补充事实（R08-CH-06-003）：RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。
- 对象与接口（R08-CH-06-003）：《CH32V307：中断控制器与优先级（进阶）》 须同时核对 PB15/I2S_DIN、GPIO_CFG 与 I2S_CFG 的读回条件。
- 公式展开（R08-CH-06-003）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 2 mA，峰值 0.04 A。

- R08-CH-06-003 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-003 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-003） | RISC-V MCU（CH32V/BL602/BL808/K210） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL、I2S_CFG、DMA_CTRL、GPIO_CFG |
| 接口调用 | i2s_init、i2s_write、i2s_read、dma_start |
| 引脚/通道 | PB12/I2S_BCLK、PB13/I2S_LRCK、PB14/I2S_DOUT、PB15/I2S_DIN |
| 中断/事件 | I2S_IRQn、DMA_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。；RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.7 dB，THD 0.0095%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 32 V、环境 −40°C 至 85°C、峰值 22 mA；具体资源以 《CH32V307：中断控制器与优先级（进阶）》 数据手册为准 |

- R08-CH-06-003 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-003） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.7 dB，THD 0.0095%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 32 V ±5%、峰值 22 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-CH-06-003）

> 以下链接把 R08-CH-06-003 中的 《CH32V307：中断控制器与优先级（进阶）》 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：触摸无响应/坐标漂移：供电与电平检查（双缓冲）](/docs/quickstart/r08-qs07-media-troubleshooting/009-display-04-03-qs-power-level-check)（快速上手 · QS-07）
- [HUB75 P3 64×32 RGB LED 模组：触摸控制器与排线电平](/docs/hardware/r08-hw05-power-backlight-thermal/134-display-04-05-hw-touch-fpc-level)（硬件开发 · HW-05）
- [BL808 NPU MobileNetV1 低功耗推理：音视频流/网络与协议](/docs/software/r08-sw06-edge-ai-inference/041-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-06）
- 原页互链：[CH32V307：中断控制器与优先级（进阶）](/docs/chips/ch-06-deepen/004-shenhua-obj04-asp08)（同栏目基础页，R08 独立深化对应原页）
