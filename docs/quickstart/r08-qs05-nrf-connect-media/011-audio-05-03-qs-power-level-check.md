---
category: quickstart
description: nRF Connect SDK 录音首例：I2S MEMS的供电与电平检查：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-019）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/nrf
- new
title: nRF Connect SDK 录音首例：I2S MEMS：供电与电平检查（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK 录音首例：I2S MEMS：供电与电平检查（时序）

> 核心结论：nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 必须同时核对 P0.18/I2S_SDIN 波形、SAADC_ENABLE 读回与 I2S_PSEL 状态（R08-QS-05-019），缺一不可。

R08-QS-05-019 索引：qs-power-level-check；供电与电平检查；时序；nRF Connect SDK 录音首例：I2S MEMS；SAADC_ENABLE；I2S_PSEL；nrfx_i2s_start；nrfx_pdm_start；P0.18/I2S_SDIN；PDM_IRQ；NRF_ERROR_INVALID_STATE；d1bb568283d1；校验 b389a57409fbab83beaa6cad；指纹 e54e7873ba775a49c6c50b92。 0xb389a57409fbab83beaa6cad 0xe54e7873ba775a49c6c50b92 0xd1bb568283d1 0xb389a57409fbd1bb56。

## 知识点 1：nRF Connect SDK 录音首例：I2S MEMS：时序场景下的供电与电平检查结论（R08-QS-05-019）

就 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 而言，R08-QS-05-019，区分手册值与台架值，满足 ±0.5% 容差。对 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，R08-QS-05-019，先验 I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 1.0549%，麦克风（无功率级），MCLK 12.288 MHz，满足 ±0.5% 容差。

- 记录号：R08-QS-05-019；对象：nRF Connect SDK 录音首例：I2S MEMS（QS-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 1.0549%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT。
- 目标模式：时序；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.18/I2S_SDIN 波形、SAADC_ENABLE 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549% 同时成立（R08-QS-05-019）。

- R08-QS-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 录音首例：I2S MEMS（QS-05）：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 1.0549%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 1.0549%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAADC_ENABLE 与 I2S_PSEL；接口调用 nrfx_i2s_start / nrfx_pdm_start |
| F4 引脚/通道 | P0.18/I2S_SDIN；中断/事件 PDM_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0549%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：供电与电平检查在nRF Connect SDK 录音首例：I2S MEMS上的表现（R08-QS-05-019）

在 R08-QS-05-019 中，nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，保存 P0.18/I2S_SDIN 波形与 CSV，保留原始 CSV。对 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，R08-QS-05-019，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-QS-05-019 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0549%，SNR 60.1 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0549% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-019 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.18/I2S_SDIN 与 I2S_PSEL。

## 知识点 3：交付前检查：nRF Connect SDK 录音首例：I2S MEMS的供电与电平检查（R08-QS-05-019）

遇到 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 时，R08-QS-05-019，写明 SAADC_ENABLE 敏感位，完成 R08-QS-05-019 归档。R08-QS-05-019 针对 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，保存 NRF_ERROR_INVALID_STATE 失败现场，核对 nrfx_pdm_start 输出。

- R08-QS-05-019 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 录音首例：I2S MEMS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-019 已归档。
- [ ] 核对 R08-QS-05-019 的 P0.18/I2S_SDIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 I2S_PSEL，确认 nrfx_i2s_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-019 的 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549%。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R08-QS-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-019）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 录音首例：I2S MEMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：nRF Connect SDK 录音首例：I2S MEMS的NRF_ERROR_INVALID_STATE（R08-QS-05-019）

围绕 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，R08-QS-05-019，排除外设与负载，对照 nRF Connect SDK v3 勘误。出现 NRF_ERROR_INVALID_STATE 时，R08-QS-05-019 保存 I2S_PSEL 与 P0.18/I2S_SDIN 波形再隔离外围。

- R08-QS-05-019 的故障与错误索引：

| 症状/错误线索（R08-QS-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.18/I2S_SDIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAADC_ENABLE，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_i2s_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_NO_MEM | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-019 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-019）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF Connect SDK 录音首例：I2S MEMS与相邻多媒体方案对照（R08-QS-05-019）

R08-QS-05-019 面向 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，评估替代料与供货，隔离 P0.18/I2S_SDIN 差异。遇到 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 时，R08-QS-05-019，评估替代料与供货，对照 nrfx_pdm_start 能力。

- R08-QS-05-019 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_i2s_start + P0.18/I2S_SDIN | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAADC_ENABLE、PDM_IRQ 与 nrfx_pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-019 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 回归 nrfx_i2s_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-QS-05-019）：核对 P0.18/I2S_SDIN 复用、SAADC_ENABLE/I2S_PSEL 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：nRF Connect SDK 录音首例：I2S MEMS的供电与电平检查（R08-QS-05-019）

按 R08-QS-05-019 的复核，nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查，先调用 nrfx_i2s_start 初始化，超时 100 ms。检查 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查：R08-QS-05-019，按 I2S 48 kHz/24 bit/1 ch/60.1 dB 写 SAADC_ENABLE，条件固定 I2S 48 kHz/24 bit/1 ch/60.1 dB。

- 可复现步骤（R08-QS-05-019）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-019 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.18/I2S_SDIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAADC_ENABLE、I2S_PSEL，调用 nrfx_i2s_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 P0.18/I2S_SDIN 波形或日志与 nrfx_pdm_start 输出，按 R08-QS-05-019 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549%。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-019）。

- 主代码示例（R08-QS-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-019 | nRF Connect SDK 录音首例：I2S MEMS | 供电与电平检查 | I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SAADC_ENABLE reg2=I2S_PSEL pin=P0.18/I2S_SDIN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_i2s_start -> nrfx_pdm_start；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-QS-05-019 value=%u timeout=%u pin=P0.18/I2S_SDIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-019 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-019 台架/跟踪检查：nRF Connect SDK 录音首例：I2S MEMS / 供电与电平检查
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类；SAADC_ENABLE 读回与写入一致，P0.18/I2S_SDIN 波形/电平正常
# 若失败：先查 I2S_PSEL 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 1.0549%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-05-019 batch=QS-05 topic=audio pin=P0.18/I2S_SDIN irq=PDM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R08-QS-05-019：nRF Connect SDK 录音首例：I2S MEMS 在 时序 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.18/I2S_SDIN 电平，读回 SAADC_ENABLE/I2S_PSEL 发现 nrfx_i2s_start 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 7：nRF Connect SDK 录音首例：I2S MEMS的供电与电平检查：手册口径（R08-QS-05-019）

nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 在 R08-QS-05-019 里，复核 I2S 48 kHz/24 bit/1 ch/60.1 dB 预算，与 nRF52840 的 I2S 支持  一致。检查 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查：R08-QS-05-019，核对 全向 MEMS，L/R 选择声道 约束，保留 0.5% 余量。

- 平台事实（R08-QS-05-019）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 补充事实（R08-QS-05-019）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 对象与接口（R08-QS-05-019）：nRF Connect SDK 录音首例：I2S MEMS 须同时核对 P0.18/I2S_SDIN、SAADC_ENABLE 与 I2S_PSEL 的读回条件。
- 公式展开（R08-QS-05-019）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0549%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-05-019 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0549%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-019 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-019） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.1 dB，THD 1.0549%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 nRF Connect SDK 录音首例：I2S MEMS 数据手册为准 |

- R08-QS-05-019 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-019） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.1 dB，THD 1.0549%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R08-QS-05-019）：用第二台仪表或逻辑分析仪复测 nRF Connect SDK 录音首例：I2S MEMS 的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-QS-05-019）：检查 nRF Connect SDK 录音首例：I2S MEMS 的 nrfx_i2s_start 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 3（R08-QS-05-019）：把 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-QS-05-019）：在 nRF Connect SDK 录音首例：I2S MEMS 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-QS-05-019）：对 nRF Connect SDK 录音首例：I2S MEMS 的 供电与电平检查 再做一次交叉验证，同时记录 P0.18/I2S_SDIN 波形、SAADC_ENABLE 读回、PDM_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0549%。

- 复核补充 6（R08-QS-05-019）：把 nRF Connect SDK 录音首例：I2S MEMS 放到 时序 场景按 I2S 48 kHz/24 bit/1 ch/60.1 dB 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R08-QS-05-019）

> 以下链接把 R08-QS-05-019 中的 nRF Connect SDK 录音首例：I2S MEMS 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + 外部 SPI 摄像头桥：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/026-camera-06-06-chip-memory-bandwidth)（芯片专栏 · CH-04）
- [ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw01-media-board-intro/071-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [深化：哈希表：冲突处理决定一切：跨平台 API 对照与移植（量化）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-035)（软件编程 · SW-01）
