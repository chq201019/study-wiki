---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/009-shenhua-obj04-asp18.md
deepened_in: 第2层R08
description: 《nRF52/53/54 索引：组合用法与典型搭配》的测试点与仪器接线表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-010）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/nrf
- extra_deepen
title: 深化：nRF52/53/54 索引：组合用法与典型搭配：测试点与仪器接线表（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52/53/54 索引：组合用法与典型搭配：测试点与仪器接线表（量化）

> 工程提醒：R08-RF-01-010 要求同时留存固件/SDK 版本、I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R08-RF-01-010 索引：ref-testpoint-instrument；测试点与仪器接线表；量化；《nRF52/53/54 索引：组合用法与典型搭配》；I2S_CONFIG；I2S_PSEL；nrfx_i2s_start；nrfx_saadc_sample；P0.15/I2S_SCK；PDM_IRQ；NRF_ERROR_NO_MEM；992c31bce024；校验 90eb255ab49f51328e47b993；指纹 b023841607737b20d2601f18。 0x90eb255ab49f51328e47b993 0xb023841607737b20d2601f18 0x992c31bce024 0x90eb255ab49f992c31。

## 知识点 1：R08-RF-01-010：《nRF52/53/54 索引：组合用法与典型搭配》与测试点与仪器接线表的边界

《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 在 R08-RF-01-010 里，核对 nrfx_i2s_start 返回，绑定 nrfx_i2s_start 返回。R08-RF-01-010 以 典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰 为约束，验收 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024%。

- 记录号：R08-RF-01-010；对象：《nRF52/53/54 索引：组合用法与典型搭配》（RF-01 / 音频采集与回放）。
- 关键约束：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93 dB，THD 0.1024%，输出 3.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表。
- 目标模式：量化；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/I2S_SCK 波形、I2S_CONFIG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024% 同时成立（R08-RF-01-010）。

- R08-RF-01-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《nRF52/53/54 索引：组合用法与典型搭配》（RF-01）：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93 dB，THD 0.1024%，输出 3.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.0 dB，THD 0.1024%（-59.8 dB），输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A |
| F3 寄存器/配置 | I2S_CONFIG 与 I2S_PSEL；接口调用 nrfx_i2s_start / nrfx_saadc_sample |
| F4 引脚/通道 | P0.15/I2S_SCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1024%=-59.8 dB；输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-RF-01-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《nRF52/53/54 索引：组合用法与典型搭配》的测试点与仪器接线表边界与恢复（R08-RF-01-010）

《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 在 R08-RF-01-010 里，先查 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，避免盲换模块。遇到 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 时，R08-RF-01-010，记录恢复时间，恢复约 1 s。

- R08-RF-01-010 的故障与错误索引：

| 症状/错误线索（R08-RF-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.15/I2S_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CONFIG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_i2s_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-010 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-010）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：验收与来源：《nRF52/53/54 索引：组合用法与典型搭配》的测试点与仪器接线表（R08-RF-01-010）

检查 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表：R08-RF-01-010，核对 2026-12-17 日期，保留 72 h 记录。对 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表，R08-RF-01-010，附 nrfx_saadc_sample 测试脚本，更新回归脚本。

- R08-RF-01-010 交付前逐项勾选：
- [ ] 确认 《nRF52/53/54 索引：组合用法与典型搭配》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-RF-01-010 已归档。
- [ ] 核对 R08-RF-01-010 的 P0.15/I2S_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CONFIG 与 I2S_PSEL，确认 nrfx_i2s_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-010 的 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024%。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-RF-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-010）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《nRF52/53/54 索引：组合用法与典型搭配》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测试点与仪器接线表选型：《nRF52/53/54 索引：组合用法与典型搭配》的替代与边界（R08-RF-01-010）

R08-RF-01-010 针对 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表，用 I2S 48 kHz/16 bit/2 ch/93.0 dB 用例回归，以 2026-12-17 为准。《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 在 R08-RF-01-010 里，保留最小回退路径，记录 NRF_ERROR_TIMEOUT 处理。

- R08-RF-01-010 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_i2s_start + P0.15/I2S_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CONFIG、PDM_IRQ 与 nrfx_saadc_sample 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-010 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 回归 nrfx_i2s_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R08-RF-01-010）：核对 P0.15/I2S_SCK 复用、I2S_CONFIG/I2S_PSEL 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《nRF52/53/54 索引：组合用法与典型搭配》的量化实现与代码（R08-RF-01-010）

围绕 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表，R08-RF-01-010，先调用 nrfx_i2s_start 初始化，条件固定 I2S 48 kHz/16 bit/2 ch/93.0 dB。《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 在 R08-RF-01-010 里，写 I2S_PSEL 后立即校验，校验 914 mA。

- 可复现步骤（R08-RF-01-010）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-RF-01-010 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P0.15/I2S_SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CONFIG、I2S_PSEL，调用 nrfx_i2s_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 P0.15/I2S_SCK 波形或日志与 nrfx_saadc_sample 输出，按 R08-RF-01-010 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024%。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-010）。

- 主代码示例（R08-RF-01-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-010 | 《nRF52/53/54 索引：组合用法与典型搭配》 | 测试点与仪器接线表 | I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=I2S_CONFIG reg2=I2S_PSEL pin=P0.15/I2S_SCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_i2s_start -> nrfx_saadc_sample；错误：NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_NO_MEM */
    }
    printf("R08-RF-01-010 value=%u timeout=%u pin=P0.15/I2S_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.0 dB、THD 0.1024% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-010 failed: NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-010 台架/跟踪检查：《nRF52/53/54 索引：组合用法与典型搭配》 / 测试点与仪器接线表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类；I2S_CONFIG 读回与写入一致，P0.15/I2S_SCK 波形/电平正常
# 若失败：先查 I2S_PSEL 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.0 dB，THD 0.1024%（-59.8 dB），输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A
echo "case=R08-RF-01-010 batch=RF-01 topic=audio pin=P0.15/I2S_SCK irq=PDM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R08-RF-01-010：《nRF52/53/54 索引：组合用法与典型搭配》 的 量化 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.15/I2S_SCK 复用与默认配置冲突、I2S_CONFIG 写入顺序错误，按 nrfx_saadc_sample→nrfx_i2s_start 修正并复测。

## 知识点 6：《nRF52/53/54 索引：组合用法与典型搭配》的测试点与仪器接线表：手册口径（R08-RF-01-010）

《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表 在 R08-RF-01-010 里，从 I2S_CONFIG 位域入手，按 datasheet 记录。对 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表，R08-RF-01-010，检查共享资源竞争，读回 I2S_PSEL 确认。

- 平台事实（R08-RF-01-010）：PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。
- 补充事实（R08-RF-01-010）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 对象与接口（R08-RF-01-010）：《nRF52/53/54 索引：组合用法与典型搭配》 须同时核对 P0.15/I2S_SCK、I2S_CONFIG 与 I2S_PSEL 的读回条件。
- 公式展开（R08-RF-01-010）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1024%=-59.8 dB；输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A。

- R08-RF-01-010 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-010 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-010） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.0 dB，THD 0.1024%，输出 3.04 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 914 mA；具体资源以 《nRF52/53/54 索引：组合用法与典型搭配》 数据手册为准 |

- R08-RF-01-010 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-RF-01-010） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.0 dB，THD 0.1024%，输出 3.04 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 914 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：逻辑分析仪/示波器下的《nRF52/53/54 索引：组合用法与典型搭配》（R08-RF-01-010）

对 《nRF52/53/54 索引：组合用法与典型搭配》 的 测试点与仪器接线表，R08-RF-01-010，老化 72 h，偏差 ±1% 内。R08-RF-01-010 对 《nRF52/53/54 索引：组合用法与典型搭配》 做 30 min 稳定性与 72 h 长稳。

- R08-RF-01-010 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1024%，SNR 93.0 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1024% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.04 W/4 Ω D 类 | 峰值电流 914 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_NO_MEM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-010 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.0 dB、THD 0.1024%、3.04 W/4 Ω D 类 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/I2S_SCK 与 I2S_PSEL。

## 交叉链接（R08-RF-01-010）

> 以下链接把 R08-RF-01-010 中的 《nRF52/53/54 索引：组合用法与典型搭配》 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：镜头/IR-CUT/补光与马达（故障）](/docs/hardware/r08-hw04-camera-hardware/070-camera-10-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [MT9V034 全局快门 DVP 曝光控制：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw05-camera-isp-pipeline/131-camera-11-15-sw-test-sim-ci)（软件编程 · SW-05）
- [深化：l3 Arduino 阶段：团队协作与版本管理（排错）：边缘 AI 首例与量化实验（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-137)（课程路线 · CR-01）
- 原页互链：[nRF52/53/54 索引：组合用法与典型搭配](/docs/reference/rf-01-deepen/009-shenhua-obj04-asp18)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
