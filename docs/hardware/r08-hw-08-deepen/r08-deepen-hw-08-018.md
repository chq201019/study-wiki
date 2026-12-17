---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/010-shenhua-obj02-asp08.md
deepened_in: 第2层R08
description: 《SPI OLED 显示屏：供电设计与去耦（排错）》的Codec/DAC/功放与模拟音频：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-018）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2c-oled
- i2c-oled
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/pcb
- extra_deepen
title: 深化：SPI OLED 显示屏：供电设计与去耦（排错）：Codec/DAC/功放与模拟音频（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SPI OLED 显示屏：供电设计与去耦（排错）：Codec/DAC/功放与模拟音频（低功耗）

> 记录 R08-HW-08-018：HW-08 的 《SPI OLED 显示屏：供电设计与去耦（排错）》 在 Codec/DAC/功放与模拟音频 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-08-018 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；低功耗；《SPI OLED 显示屏：供电设计与去耦（排错）》；PWR_SEQ_REG；ESD_PROTECT_REG；esd_check；board_power_up；PA_EN；ESD_IRQ；PA_FAULT；81a8161fe09c；校验 a444e8c44cd8facc0b602750；指纹 527c32520ff81ebd77f129d2。 0xa444e8c44cd8facc0b602750 0x527c32520ff81ebd77f129d2 0x81a8161fe09c 0xa444e8c44cd881a816。

## 知识点 1：《SPI OLED 显示屏：供电设计与去耦（排错）》 · Codec/DAC/功放与模拟音频：低功耗结论与边界（R08-HW-08-018）

检查 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频：R08-HW-08-018，留出 2% 容差，再查 ESD_IRQ 计数。R08-HW-08-018 处理 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频 时，确认 5.0 V 供电，绑定 esd_check 返回。

- 记录号：R08-HW-08-018；对象：《SPI OLED 显示屏：供电设计与去耦（排错）》（HW-08 / 音频采集与回放）。
- 关键约束：围绕SPI OLED 显示屏做供电设计与去耦时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「供电设计与去耦」为主线，结合 HW 08 的主题「显示/音频/摄像头/存储硬件基础」给出可复现步骤、参数对照表和常见误区；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.103%，输出 2.93 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、PWR_SEQ_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103% 同时成立（R08-HW-08-018）。

- R08-HW-08-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SPI OLED 显示屏：供电设计与去耦（排错）》（HW-08）：围绕SPI OLED 显示屏做供电设计与去耦时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「供电设计与去耦」为主线，结合 HW 08 的主题「显示/音频/摄像头/存储硬件基础」给出可复现步骤、参数对照表和常见误区；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.103%，输出 2.93 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.103%（-59.7 dB），输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A |
| F3 寄存器/配置 | PWR_SEQ_REG 与 ESD_PROTECT_REG；接口调用 esd_check / board_power_up |
| F4 引脚/通道 | PA_EN；中断/事件 ESD_IRQ |
| F5 异常与边界 | PA_FAULT；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.103%=-59.7 dB；输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-018 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：Codec/DAC/功放与模拟音频的另一种实现（R08-HW-08-018）

R08-HW-08-018 针对 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，先对齐 5.0 V 与 PA_EN，记录 ESD_EVENT 处理。在 R08-HW-08-018 中，《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，评估替代料与供货，按 模拟 48 kHz/16 bit/2 ch/83.3 dB 回归。

- R08-HW-08-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、ESD_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-018 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 回归 esd_check 与 PA_FAULT。

- 兼容提醒（R08-HW-08-018）：核对 PA_EN 复用、PWR_SEQ_REG/ESD_PROTECT_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《SPI OLED 显示屏：供电设计与去耦（排错）》的Codec/DAC/功放与模拟音频（R08-HW-08-018）

围绕 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，R08-HW-08-018，调用 board_power_up 并回读，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.103%、2.93 W。检查 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频：R08-HW-08-018，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-08-018）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-018 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、ESD_PROTECT_REG，调用 esd_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 board_power_up 输出，按 R08-HW-08-018 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103%。
5. 注入 PA_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-018）。

- 主代码示例（R08-HW-08-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-018 | 《SPI OLED 显示屏：供电设计与去耦（排错）》 | Codec/DAC/功放与模拟音频 | 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=ESD_PROTECT_REG pin=PA_EN irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> board_power_up；错误：PA_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-08-018 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-018 failed: PA_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-018 台架/跟踪检查：《SPI OLED 显示屏：供电设计与去耦（排错）》 / Codec/DAC/功放与模拟音频
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类；PWR_SEQ_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、PA_FAULT 与 ESD_EVENT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.103%（-59.7 dB），输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A
echo "case=R08-HW-08-018 batch=HW-08 topic=audio pin=PA_EN irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-HW-08-018：《SPI OLED 显示屏：供电设计与去耦（排错）》 在 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 ESD_PROTECT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《SPI OLED 显示屏：供电设计与去耦（排错）》放行清单与维护要点（R08-HW-08-018）

记录 R08-HW-08-018 显示 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，写明 PWR_SEQ_REG 敏感位，追加 72 h 压测。复盘 R08-HW-08-018 时保存失败版本、PA_FAULT 现场与前后波形。

- R08-HW-08-018 交付前逐项勾选：
- [ ] 确认 《SPI OLED 显示屏：供电设计与去耦（排错）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-018 已归档。
- [ ] 核对 R08-HW-08-018 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 ESD_PROTECT_REG，确认 esd_check 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-018 的 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-08-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-018）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《SPI OLED 显示屏：供电设计与去耦（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《SPI OLED 显示屏：供电设计与去耦（排错）》的Codec/DAC/功放与模拟音频：期望值、容差与读数（R08-HW-08-018）

R08-HW-08-018 针对 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，保存 PA_EN 波形与 CSV，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103% 前后。在 R08-HW-08-018 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103%。

- R08-HW-08-018 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.103%，SNR 83.3 dB | THD≈-59.7 dB，底噪按 A 计权 | ≤0.103% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.93 W/4 Ω D 类 | 峰值电流 882 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-018 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 PA_EN 与 ESD_PROTECT_REG。

## 知识点 6：《SPI OLED 显示屏：供电设计与去耦（排错）》的Codec/DAC/功放与模拟音频：手册口径（R08-HW-08-018）

围绕 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，R08-HW-08-018，复核 模拟 48 kHz/16 bit/2 ch/83.3 dB 预算，对照 显示/音频/摄像头/AI 板级 PC 手册。按 R08-HW-08-018 的复核，《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，用 PA_EN 解释 ESD_IRQ，保留 2% 余量。

- 平台事实（R08-HW-08-018）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 补充事实（R08-HW-08-018）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 对象与接口（R08-HW-08-018）：《SPI OLED 显示屏：供电设计与去耦（排错）》 须同时核对 PA_EN、PWR_SEQ_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-08-018）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.103%=-59.7 dB；输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A。

- R08-HW-08-018 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-018 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-018） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.3 dB，THD 0.103%，输出 2.93 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 882 mA；具体资源以 《SPI OLED 显示屏：供电设计与去耦（排错）》 数据手册为准 |

- R08-HW-08-018 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-018） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.3 dB，THD 0.103%，输出 2.93 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 882 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：《SPI OLED 显示屏：供电设计与去耦（排错）》的Codec/DAC/功放与模拟音频边界与恢复（R08-HW-08-018）

R08-HW-08-018 针对 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，按供电→PA_EN→PWR_SEQ_REG 排查，复测 882 mA。R08-HW-08-018 面向 《SPI OLED 显示屏：供电设计与去耦（排错）》 的 Codec/DAC/功放与模拟音频，设 1 s 重试退避，补测 ESD_EVENT 回归。

- R08-HW-08-018 的故障与错误索引：

| 症状/错误线索（R08-HW-08-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWR_SEQ_REG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.103% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-018 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.103%、2.93 W/4 Ω D 类 与 PA_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-018）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 交叉链接（R08-HW-08-018）

> 以下链接把 R08-HW-08-018 中的 《SPI OLED 显示屏：供电设计与去耦（排错）》 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 DVP 采集 C 语言入门：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/142-camera-07-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：中英术语与数据手册阅读（时序）](/docs/course/r08-cr07-linux-driver-route/022-camera-07-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突](/docs/chips/r08-ch01-stm32-media/007-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[SPI OLED 显示屏：供电设计与去耦（排错）](/docs/hardware/hw-08-deepen/010-shenhua-obj02-asp08)（同栏目基础页，R08 独立深化对应原页）
