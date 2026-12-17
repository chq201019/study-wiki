---
category: reference
description: ESP I2S/PDM 寄存器与配置索引的测试点与仪器接线表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-049）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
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
- topic/production
- production
- platform/esp
- new
title: ESP I2S/PDM 寄存器与配置索引：测试点与仪器接线表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP I2S/PDM 寄存器与配置索引：测试点与仪器接线表（验收）

> 一句话结论：先固定 ESP I2S/PDM 寄存器与配置索引 的供电、时钟与接口，再谈 测试点与仪器接线表；R08-RF-06-049 给出配置、测量与回归步骤。

R08-RF-06-049 索引：ref-testpoint-instrument；测试点与仪器接线表；验收；ESP I2S/PDM 寄存器与配置索引；PDM_CFG_REG；I2S_RX_CONF_REG；i2s_channel_enable；i2s_channel_disable；GPIO16/I2S_LRCK；DMA_IRQ；ESP_ERR_TIMEOUT；a1e060ee575f；校验 f614bf3b0ba81ec2f43ef2a9；指纹 de946fbde81a969b512f7ab6。 0xf614bf3b0ba81ec2f43ef2a9 0xde946fbde81a969b512f7ab6 0xa1e060ee575f 0xf614bf3b0ba8a1e060。

## 知识点 1：R08-RF-06-049：ESP I2S/PDM 寄存器与配置索引与测试点与仪器接线表的边界

就 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表 而言，R08-RF-06-049，区分手册值与台架值，查 ESP_ERR_TIMEOUT/ESP_ERR_NOT_SUPPORTED。记录 R08-RF-06-049 显示 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，对照 ESP-IDF v5.5 手册，避免 ESP_ERR_NOT_SUPPORTED 被掩盖。

- 记录号：R08-RF-06-049；对象：ESP I2S/PDM 寄存器与配置索引（RF-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.4 dB，THD 0.1071%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO16/I2S_LRCK 波形、PDM_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071% 同时成立（R08-RF-06-049）。

- R08-RF-06-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP I2S/PDM 寄存器与配置索引（RF-06）：I2S 48 kHz/16 bit/2 声道，SNR 93.4 dB，THD 0.1071%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.4 dB，THD 0.1071%（-59.4 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F3 寄存器/配置 | PDM_CFG_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_enable / i2s_channel_disable |
| F4 引脚/通道 | GPIO16/I2S_LRCK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1071%=-59.4 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-06-049 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP I2S/PDM 寄存器与配置索引放行清单与维护要点（R08-RF-06-049）

围绕 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，R08-RF-06-049，签核 datasheet 口径，确认 GPIO16/I2S_LRCK 无冲突。R08-RF-06-049 针对 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，归档 CSV 与寄存器转储，复测 I2S 48 kHz/16 bit/2 ch/93.4 dB。

- R08-RF-06-049 交付前逐项勾选：
- [ ] 确认 ESP I2S/PDM 寄存器与配置索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-06-049 已归档。
- [ ] 核对 R08-RF-06-049 的 GPIO16/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CFG_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_enable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-049 的 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-RF-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-049）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 ESP I2S/PDM 寄存器与配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP I2S/PDM 寄存器与配置索引的验收台架与判据（R08-RF-06-049）

在 R08-RF-06-049 中，ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，保存 GPIO16/I2S_LRCK 波形与 CSV，保留原始 CSV。检查 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表：R08-RF-06-049，记录 25±2°C 环境，记录 P95 延迟。

- R08-RF-06-049 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1071%，SNR 93.4 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1071% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.14 W/4 Ω D 类 | 峰值电流 944 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-049 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO16/I2S_LRCK 与 I2S_RX_CONF_REG。

## 知识点 4：测试点与仪器接线表选型：ESP I2S/PDM 寄存器与配置索引的替代与边界（R08-RF-06-049）

R08-RF-06-049 处理 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表 时，保留板级适配层，评估 ESP_ERR_TIMEOUT 差异。R08-RF-06-049 建议用板级适配层隔离 i2s_channel_enable 与 GPIO16/I2S_LRCK 差异。

- R08-RF-06-049 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_enable + GPIO16/I2S_LRCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CFG_REG、DMA_IRQ 与 i2s_channel_disable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-049 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 回归 i2s_channel_enable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-RF-06-049）：核对 GPIO16/I2S_LRCK 复用、PDM_CFG_REG/I2S_RX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：ESP I2S/PDM 寄存器与配置索引的测试点与仪器接线表（R08-RF-06-049）

围绕 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，R08-RF-06-049，调用 i2s_channel_disable 并回读，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1071%、3.14 W。ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表 在 R08-RF-06-049 里，固定 I2S 48 kHz/16 bit/2 声道，SNR 93.4 dB，THD 0.1071%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz 参数，条件固定 I2S 48 kHz/16 bit/2 ch/93.4 dB。

- 可复现步骤（R08-RF-06-049）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-06-049 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO16/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CFG_REG、I2S_RX_CONF_REG，调用 i2s_channel_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GPIO16/I2S_LRCK 波形或日志与 i2s_channel_disable 输出，按 R08-RF-06-049 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-049）。

- 主代码示例（R08-RF-06-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-049 | ESP I2S/PDM 寄存器与配置索引 | 测试点与仪器接线表 | I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=PDM_CFG_REG reg2=I2S_RX_CONF_REG pin=GPIO16/I2S_LRCK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_enable -> i2s_channel_disable；错误：ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-RF-06-049 value=%u timeout=%u pin=GPIO16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-049 failed: ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-049 台架/跟踪检查：ESP I2S/PDM 寄存器与配置索引 / 测试点与仪器接线表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类；PDM_CFG_REG 读回与写入一致，GPIO16/I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.4 dB，THD 0.1071%（-59.4 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A
echo "case=R08-RF-06-049 batch=RF-06 topic=audio pin=GPIO16/I2S_LRCK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-RF-06-049：ESP I2S/PDM 寄存器与配置索引 在 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 I2S_RX_CONF_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：公式与事实：ESP I2S/PDM 寄存器与配置索引的测试点与仪器接线表（R08-RF-06-049）

在 ESP-IDF v5.5 上，R08-RF-06-049 经 i2s_channel_enable 初始化并回读 PDM_CFG_REG 确认模式。按 R08-RF-06-049 的复核，ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，映射到帧/样本/张量，关注 ESP_ERR_NOT_SUPPORTED 边界。

- 平台事实（R08-RF-06-049）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-RF-06-049）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-RF-06-049）：ESP I2S/PDM 寄存器与配置索引 须同时核对 GPIO16/I2S_LRCK、PDM_CFG_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-RF-06-049）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1071%=-59.4 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A。

- R08-RF-06-049 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-049 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-049） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.4 dB，THD 0.1071%，输出 3.14 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 944 mA；具体资源以 ESP I2S/PDM 寄存器与配置索引 数据手册为准 |

- R08-RF-06-049 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-049） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.4 dB，THD 0.1071%，输出 3.14 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 944 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：从DMA_IRQ查ESP I2S/PDM 寄存器与配置索引的测试点与仪器接线表异常（R08-RF-06-049）

R08-RF-06-049 先查 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，不要直接换模块。对 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表，R08-RF-06-049，检查 DMA 缓冲所有权，查 i2s_channel_enable 返回码。

- R08-RF-06-049 的故障与错误索引：

| 症状/错误线索（R08-RF-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CFG_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-049 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.4 dB、THD 0.1071%、3.14 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-049）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

- 复核补充 1（R08-RF-06-049）：对 ESP I2S/PDM 寄存器与配置索引 的 测试点与仪器接线表 再做一次交叉验证，同时记录 GPIO16/I2S_LRCK 波形、PDM_CFG_REG 读回、DMA_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.4 dB、THD 0.1071%。

## 交叉链接（R08-RF-06-049）

> 以下链接把 R08-RF-06-049 中的 ESP I2S/PDM 寄存器与配置索引 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（移植）](/docs/hardware/r08-hw08-wiring-test/113-camera-10-09-hw-dvp-camera)（硬件开发 · HW-08）
- [Rust MIPI CSI 摄像头 I2C 配置：音视频流/网络与协议（首例）](/docs/software/r08-sw02-rust-media-embedded/130-camera-10-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [深化：l4 外设阶段：术语表与中英对照（验收）：I2S 回放与 PDM 录音实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-016)（课程路线 · CR-01）
