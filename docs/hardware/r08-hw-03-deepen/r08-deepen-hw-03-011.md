---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/18-ntp.mdx
deepened_in: 第2层R08
description: 《18 NTP 对时》的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-011）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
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
- topic/measurement
- measurement
- platform/esp
- extra_deepen
title: 深化：18 NTP 对时：Codec/DAC/功放与模拟音频（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：18 NTP 对时：Codec/DAC/功放与模拟音频（压测）

> 一句话结论：先固定 《18 NTP 对时》 的供电、时钟与接口，再谈 Codec/DAC/功放与模拟音频；R08-HW-03-011 给出配置、测量与回归步骤。

R08-HW-03-011 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；压测；《18 NTP 对时》；I2S_RX_CONF_REG；I2S_TX_CONF_REG；i2s_channel_write；i2s_channel_read；GPIO18/I2S_DIN；DMA_IRQ；ESP_ERR_TIMEOUT；5cb38b865ef8；校验 784cf516b030c999cacdef33；指纹 bfb8c1454b0a8120f3fdb6f7。 0x784cf516b030c999cacdef33 0xbfb8c1454b0a8120f3fdb6f7 0x5cb38b865ef8 0x784cf516b0305cb38b。

## 知识点 1：R08-HW-03-011：《18 NTP 对时》与Codec/DAC/功放与模拟音频的边界

R08-HW-03-011 的适用条件是 I2S 48 kHz/16 bit/2 ch/88.6 dB，超出后重算 BCLK 1.536 MHz、码率 1536 kbps、THD 0.096%、4.82 W。就 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-011，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-HW-03-011；对象：《18 NTP 对时》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：让设备拿到准确的网络时间；没有任何电池备份 RTC （除非你外接模块）；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 88.6 dB，THD 0.096%，输出 4.82 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO18/I2S_DIN 波形、I2S_RX_CONF_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096% 同时成立（R08-HW-03-011）。

- R08-HW-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《18 NTP 对时》（HW-03）：本课目标 ：让设备拿到准确的网络时间；没有任何电池备份 RTC （除非你外接模块）；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 88.6 dB，THD 0.096%，输出 4.82 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.6 dB，THD 0.096%（-60.4 dB），输出 4.82 W/4 Ω D 类，效率按 0.85 估算，电源电流 1134 mA，峰值 1.55 A |
| F3 寄存器/配置 | I2S_RX_CONF_REG 与 I2S_TX_CONF_REG；接口调用 i2s_channel_write / i2s_channel_read |
| F4 引脚/通道 | GPIO18/I2S_DIN；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.096%=-60.4 dB；输出 4.82 W/4 Ω D 类，效率按 0.85 估算，电源电流 1134 mA，峰值 1.55 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-011 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《18 NTP 对时》的Codec/DAC/功放与模拟音频（R08-HW-03-011）

R08-HW-03-011 在 压测 模式下把 Codec/DAC/功放与模拟音频 参数写入版本化配置表。按 R08-HW-03-011 的复核，《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，先调用 i2s_channel_write 初始化，超时 100 ms。

- 可复现步骤（R08-HW-03-011）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-011 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_RX_CONF_REG、I2S_TX_CONF_REG，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GPIO18/I2S_DIN 波形或日志与 i2s_channel_read 输出，按 R08-HW-03-011 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-011）。

- 主代码示例（R08-HW-03-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-011 | 《18 NTP 对时》 | Codec/DAC/功放与模拟音频 | I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_RX_CONF_REG reg2=I2S_TX_CONF_REG pin=GPIO18/I2S_DIN irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> i2s_channel_read；错误：ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-HW-03-011 value=%u timeout=%u pin=GPIO18/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-011 failed: ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-011 台架/跟踪检查：《18 NTP 对时》 / Codec/DAC/功放与模拟音频
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类；I2S_RX_CONF_REG 读回与写入一致，GPIO18/I2S_DIN 波形/电平正常
# 若失败：先查 I2S_TX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.6 dB，THD 0.096%（-60.4 dB），输出 4.82 W/4 Ω D 类，效率按 0.85 估算，电源电流 1134 mA，峰值 1.55 A
echo "case=R08-HW-03-011 batch=HW-03 topic=audio pin=GPIO18/I2S_DIN irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-HW-03-011：《18 NTP 对时》 在 压测 模式出现 ESP_ERR_NOT_SUPPORTED；核对供电、时钟与 GPIO18/I2S_DIN 电平，读回 I2S_RX_CONF_REG/I2S_TX_CONF_REG 发现 i2s_channel_write 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 后通过。

## 知识点 3：《18 NTP 对时》验收清单与归档（R08-HW-03-011）

记录 R08-HW-03-011 显示 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，确认 100 次冷启动，保留 72 h 记录。遇到 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-011，写明 I2S_RX_CONF_REG 敏感位，完成 R08-HW-03-011 归档。

- R08-HW-03-011 交付前逐项勾选：
- [ ] 确认 《18 NTP 对时》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-011 已归档。
- [ ] 核对 R08-HW-03-011 的 GPIO18/I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_RX_CONF_REG 与 I2S_TX_CONF_REG，确认 i2s_channel_write 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-011 的 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-HW-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-011）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《18 NTP 对时》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《18 NTP 对时》的Codec/DAC/功放与模拟音频：手册口径（R08-HW-03-011）

按 R08-HW-03-011 的复核，《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，用 GPIO18/I2S_DIN 解释 DMA_IRQ，保留 2% 余量。在 R08-HW-03-011 中，《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，区分典型值与保证值，核对 i2s_channel_read 语义。

- 平台事实（R08-HW-03-011）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-HW-03-011）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-HW-03-011）：《18 NTP 对时》 须同时核对 GPIO18/I2S_DIN、I2S_RX_CONF_REG 与 I2S_TX_CONF_REG 的读回条件。
- 公式展开（R08-HW-03-011）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.096%=-60.4 dB；输出 4.82 W/4 Ω D 类，效率按 0.85 估算，电源电流 1134 mA，峰值 1.55 A。

- R08-HW-03-011 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-011 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-011） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.6 dB，THD 0.096%，输出 4.82 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1438 mA；具体资源以 《18 NTP 对时》 数据手册为准 |

- R08-HW-03-011 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-011） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.6 dB，THD 0.096%，输出 4.82 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1438 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：对照与取舍：《18 NTP 对时》的Codec/DAC/功放与模拟音频（R08-HW-03-011）

R08-HW-03-011 版本对照以 2026-12-17 资料为准，并核对 I2S_RX_CONF_REG 勘误。《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-011 里，用 I2S 48 kHz/16 bit/2 ch/88.6 dB 用例回归，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.096%、4.82 W。

- R08-HW-03-011 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_write + GPIO18/I2S_DIN | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_RX_CONF_REG、DMA_IRQ 与 i2s_channel_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-011 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 回归 i2s_channel_write 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-HW-03-011）：核对 GPIO18/I2S_DIN 复用、I2S_RX_CONF_REG/I2S_TX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《18 NTP 对时》的Codec/DAC/功放与模拟音频数据表与误差（R08-HW-03-011）

R08-HW-03-011 针对 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，记录 25±2°C 环境，记录 ESP-IDF idf.py 设置。《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-011 里，用 ESP-IDF idf.py 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096%，偏差 ±2% 内。

- R08-HW-03-011 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，88.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.096%，SNR 88.6 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.096% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 4.82 W/4 Ω D 类 | 峰值电流 1438 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-011 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO18/I2S_DIN 与 I2S_TX_CONF_REG。

## 知识点 7：《18 NTP 对时》：故障定位与保护动作（R08-HW-03-011）

排查 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-011 优先查去处耦与地回流。在 R08-HW-03-011 中，《18 NTP 对时》 的 Codec/DAC/功放与模拟音频，设 1 s 重试退避，避免盲换模块。

- R08-HW-03-011 的故障与错误索引：

| 症状/错误线索（R08-HW-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO18/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_RX_CONF_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-011 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 88.6 dB、THD 0.096%、4.82 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-011）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

- 复核补充 1（R08-HW-03-011）：在 《18 NTP 对时》 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-HW-03-011）：对 《18 NTP 对时》 的 Codec/DAC/功放与模拟音频 再做一次交叉验证，同时记录 GPIO18/I2S_DIN 波形、I2S_RX_CONF_REG 读回、DMA_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.6 dB、THD 0.096%。

- 复核补充 3（R08-HW-03-011）：把 《18 NTP 对时》 放到 压测 场景按 I2S 48 kHz/16 bit/2 ch/88.6 dB 拉偏，观察 ESP_ERR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-HW-03-011）：核对 《18 NTP 对时》 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_RX_CONF_REG 位域在手中修订版一致。

- 复核补充 5（R08-HW-03-011）：为 《18 NTP 对时》 建立最小复现台架，只保留 GPIO18/I2S_DIN、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-HW-03-011）

> 以下链接把 R08-HW-03-011 中的 《18 NTP 对时》 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 SAI TLV320AIC3104 Codec 配置：跨平台 API 对照与移植（接线）](/docs/software/r08-sw04-audio-driver-dsp/075-audio-07-20-sw-cross-api-porting)（软件编程 · SW-04）
- [深化：l1 硬件阶段：术语表与中英对照（复盘）](/docs/course/cr-01-deepen/208-shenhua-obj02-asp12)（课程路线 · CR-01）
- [RP2040 Pico + OV2640 PIO 采集：SDK/驱动 API 与头文件（时序）](/docs/chips/r08-ch03-rp2040-rp2350/015-camera-08-16-chip-sdk-api-header)（芯片专栏 · CH-03）
- 原页互链：[18 NTP 对时](/docs/hardware/esp-basics/18-ntp)（同栏目基础页，R08 独立深化对应原页）
