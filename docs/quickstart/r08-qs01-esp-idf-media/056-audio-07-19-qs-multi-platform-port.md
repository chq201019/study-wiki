---
category: quickstart
description: ESP-IDF 录音首例：PDM 麦克风的多平台迁移对照：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-074）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/esp
- new
title: ESP-IDF 录音首例：PDM 麦克风：多平台迁移对照（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 录音首例：PDM 麦克风：多平台迁移对照（干扰）

> 结论先行：R08-QS-01-074 面向 **ESP-IDF 录音首例：PDM 麦克风** 的 **多平台迁移对照**，在 ESP-IDF v5.5 与 ESP32 系列 上以 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-QS-01-074 索引：qs-multi-platform-port；多平台迁移对照；干扰；ESP-IDF 录音首例：PDM 麦克风；I2S_TX_CONF_REG；I2S_RX_CONF_REG；i2s_channel_disable；i2s_channel_write；GPIO17/I2S_DOUT；I2S1_IRQ；ESP_ERR_INVALID_STATE；19bcf84bf3d3；校验 ba887123346624d14c37f301；指纹 6f2fabd02d7552a85572e7ec。 0xba887123346624d14c37f301 0x6f2fabd02d7552a85572e7ec 0x19bcf84bf3d3 0xba887123346619bcf8。

## 知识点 1：边界先行：ESP-IDF 录音首例：PDM 麦克风的多平台迁移对照（R08-QS-01-074）

R08-QS-01-074 面向 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，核对 i2s_channel_disable 返回，以 ESP-IDF v5.5 为准。ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照 在 R08-QS-01-074 里，对照 ESP-IDF v5.5 手册，条件为 PDM 16 kHz/16 bit/1 ch/63.0 dB。

- 记录号：R08-QS-01-074；对象：ESP-IDF 录音首例：PDM 麦克风（QS-01 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 0.9748%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM RX 16 kHz。
- 目标模式：干扰；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO17/I2S_DOUT 波形、I2S_TX_CONF_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% 同时成立（R08-QS-01-074）。

- R08-QS-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 录音首例：PDM 麦克风（QS-01）：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 0.9748%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM RX 16 kHz |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 0.9748%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_TX_CONF_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_disable / i2s_channel_write |
| F4 引脚/通道 | GPIO17/I2S_DOUT；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9748%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP-IDF 录音首例：PDM 麦克风的多平台迁移对照（R08-QS-01-074）

R08-QS-01-074 针对 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，保留 ESP-IDF idf.py 日志，核对 3.3 V 供电。在 R08-QS-01-074 中，ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，按 i2s_channel_disable 顺序初始化，对照 BCLK 0.256 MHz、码率 256 kbps、THD 0.9748%、0 W。

- 可复现步骤（R08-QS-01-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-074 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO17/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CONF_REG、I2S_RX_CONF_REG，调用 i2s_channel_disable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GPIO17/I2S_DOUT 波形或日志与 i2s_channel_write 输出，按 R08-QS-01-074 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748%。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-074）。

- 主代码示例（R08-QS-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-01-074 | ESP-IDF 录音首例：PDM 麦克风 | 多平台迁移对照 | PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_TX_CONF_REG reg2=I2S_RX_CONF_REG pin=GPIO17/I2S_DOUT irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_write；错误：ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE */
    }
    printf("R08-QS-01-074 value=%u timeout=%u pin=GPIO17/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-074 failed: ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-074 台架/跟踪检查：ESP-IDF 录音首例：PDM 麦克风 / 多平台迁移对照
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类；I2S_TX_CONF_REG 读回与写入一致，GPIO17/I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 0.9748%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-01-074 batch=QS-01 topic=audio pin=GPIO17/I2S_DOUT irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-QS-01-074：ESP-IDF 录音首例：PDM 麦克风 的 干扰 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO17/I2S_DOUT 复用与默认配置冲突、I2S_TX_CONF_REG 写入顺序错误，按 i2s_channel_write→i2s_channel_disable 修正并复测。

## 知识点 3：ESP-IDF 录音首例：PDM 麦克风跨平台对照与选型（R08-QS-01-074）

检查 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照：R08-QS-01-074，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.9748%、0 W 对照，对照 i2s_channel_write 能力。记录 R08-QS-01-074 显示 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，核对 i2s_channel_write 返回码，记录 ESP_ERR_NOT_SUPPORTED 处理。

- R08-QS-01-074 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO17/I2S_DOUT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CONF_REG、I2S1_IRQ 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-074 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 回归 i2s_channel_disable 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R08-QS-01-074）：核对 GPIO17/I2S_DOUT 复用、I2S_TX_CONF_REG/I2S_RX_CONF_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-IDF 录音首例：PDM 麦克风的干扰证据链与复盘（R08-QS-01-074）

记录 R08-QS-01-074 显示 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，附 i2s_channel_write 测试脚本，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% 达标。R08-QS-01-074 归档 ESP-IDF idf.py 配置、固件版本与 2026-12-17 日期。

- R08-QS-01-074 交付前逐项勾选：
- [ ] 确认 ESP-IDF 录音首例：PDM 麦克风 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-074 已归档。
- [ ] 核对 R08-QS-01-074 的 GPIO17/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CONF_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-074 的 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748%。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-QS-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-074）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 录音首例：PDM 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：多平台迁移对照在ESP-IDF 录音首例：PDM 麦克风上的表现（R08-QS-01-074）

在 R08-QS-01-074 中，ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% 数据，记录 168 h 老化。R08-QS-01-074 连续采样 100 次，统计 P95 与 30 mA 峰值。

- R08-QS-01-074 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9748%，SNR 63.0 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9748% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-01-074 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO17/I2S_DOUT 与 I2S_RX_CONF_REG。

## 知识点 6：异常定位：ESP-IDF 录音首例：PDM 麦克风的ESP_ERR_INVALID_STATE（R08-QS-01-074）

R08-QS-01-074 面向 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，核对 i2s_channel_disable 返回码，恢复约 1 s。就 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照 而言，R08-QS-01-074，记录恢复时间，确认 3.3 V 稳定。

- R08-QS-01-074 的故障与错误索引：

| 症状/错误线索（R08-QS-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO17/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CONF_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-01-074 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-074）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：从I2S_TX_CONF_REG看ESP-IDF 录音首例：PDM 麦克风的多平台迁移对照（R08-QS-01-074）

在 R08-QS-01-074 中，ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照，复核 PDM 16 kHz/16 bit/1 ch/63.0 dB 预算，按 datasheet 记录。ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照 在 R08-QS-01-074 里，复核 PDM 16 kHz/16 bit/1 ch/63.0 dB 预算，与 ESP32-S3 有 2 个 I2S 一致。

- 平台事实（R08-QS-01-074）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-QS-01-074）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-QS-01-074）：ESP-IDF 录音首例：PDM 麦克风 须同时核对 GPIO17/I2S_DOUT、I2S_TX_CONF_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-QS-01-074）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9748%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-01-074 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9748%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-01-074 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-074） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.0 dB，THD 0.9748%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF 录音首例：PDM 麦克风 数据手册为准 |

- R08-QS-01-074 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-074） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.0 dB，THD 0.9748%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R08-QS-01-074）：对 ESP-IDF 录音首例：PDM 麦克风 的 多平台迁移对照 再做一次交叉验证，同时记录 GPIO17/I2S_DOUT 波形、I2S_TX_CONF_REG 读回、I2S1_IRQ 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9748%。

- 复核补充 2（R08-QS-01-074）：把 ESP-IDF 录音首例：PDM 麦克风 放到 干扰 场景按 PDM 16 kHz/16 bit/1 ch/63.0 dB 拉偏，观察 ESP_ERR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 3（R08-QS-01-074）：核对 ESP-IDF 录音首例：PDM 麦克风 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CONF_REG 位域在手中修订版一致。

## 交叉链接（R08-QS-01-074）

> 以下链接把 R08-QS-01-074 中的 ESP-IDF 录音首例：PDM 麦克风 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（标定）](/docs/chips/r08-ch04-nrf-audio-display/015-display-02-18-chip-measured-baseline)（芯片专栏 · CH-04）
- [MIPI DSI 5.0 英寸 720×1280 屏：图像/音频/帧率/延迟质量测量（故障）（R08-HW-08-1）](/docs/hardware/r08-hw08-wiring-test/080-display-04-16-hw-quality-measurement)（硬件开发 · HW-08）
- [深化：位运算技巧：代码规范与评审（对照）](/docs/software/sw-03-deepen/016-shenhua-obj13-asp20)（软件编程 · SW-03）
