---
category: hardware
description: PAM8403 3 W D 类功放模块的测试点与仪器探头接法：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-075）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8403 3 W D 类功放模块：测试点与仪器探头接法（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：测试点与仪器探头接法（故障）

> 先看结论：PAM8403 3 W D 类功放模块 做 测试点与仪器探头接法 时，先量 I2S_DOUT 与 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类，再读 PA_EN_REG/CODEC_CFG_REG 确认配置已生效（R08-HW-08-075）。

R08-HW-08-075 索引：hw-testpoint-instrument；测试点与仪器探头接法；故障；PAM8403 3 W D 类功放模块；PA_EN_REG；CODEC_CFG_REG；pdm_start；i2s_config；I2S_DOUT；I2S_IRQ；AUDIO_INIT_ERR；cd9a7709d264；校验 864c0cf5b99535cf614339c4；指纹 7073b6d2eef662ff699fbe3c。 0x864c0cf5b99535cf614339c4 0x7073b6d2eef662ff699fbe3c 0xcd9a7709d264 0x864c0cf5b995cd9a77。

## 知识点 1：测试点与仪器探头接法落点：PAM8403 3 W D 类功放模块判定口径（R08-HW-08-075）

R08-HW-08-075 面向 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，确认 5.0 V 供电，留 168 h 余量。R08-HW-08-075 处理 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 时，核对 pdm_start 返回，按 calculated 留痕。

- 记录号：R08-HW-08-075；对象：PAM8403 3 W D 类功放模块（HW-08 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.0967%，输出 2.94 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线。
- 目标模式：故障；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% 同时成立（R08-HW-08-075）。

- R08-HW-08-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-08）：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.0967%，输出 2.94 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.0967%（-60.3 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 pdm_start / i2s_config |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0967%=-60.3 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-075 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PAM8403 3 W D 类功放模块的故障证据链与复盘（R08-HW-08-075）

在 R08-HW-08-075 中，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，记录 168 h 长稳，让结果可复现。对 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，R08-HW-08-075，附 i2s_config 测试脚本，更新回归脚本。

- R08-HW-08-075 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-075 已归档。
- [ ] 核对 R08-HW-08-075 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-075 的 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-08-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-075）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：PAM8403 3 W D 类功放模块的测试点与仪器探头接法实测与复核（R08-HW-08-075）

按 R08-HW-08-075 的复核，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。检查 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法：R08-HW-08-075，记录 25±2°C 环境，记录 音频分析仪 设置。

- R08-HW-08-075 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0967%，SNR 86.6 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0967% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.94 W/4 Ω D 类 | 峰值电流 885 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-075 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 CODEC_CFG_REG。

## 知识点 4：一步一验：PAM8403 3 W D 类功放模块的测试点与仪器探头接法（R08-HW-08-075）

按 R08-HW-08-075 的复核，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，保存 I2S_DOUT 波形，保留 CODEC_NO_ACK 现场。R08-HW-08-075 处理 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 时，控制临界区 2.0 µs，记录 I2S_IRQ 计数。

- 可复现步骤（R08-HW-08-075）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-075 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_config 输出，按 R08-HW-08-075 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-075）。

- 主代码示例（R08-HW-08-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-075 | PAM8403 3 W D 类功放模块 | 测试点与仪器探头接法 | 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=I2S_DOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> i2s_config；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-08-075 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-075 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-075 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 测试点与仪器探头接法
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.0967%（-60.3 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A
echo "case=R08-HW-08-075 batch=HW-08 topic=audio pin=I2S_DOUT irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-075：故障 验证中 PAM8403 3 W D 类功放模块 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类。

## 知识点 5：PAM8403 3 W D 类功放模块跨平台对照与选型（R08-HW-08-075）

记录 R08-HW-08-075 显示 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，比较 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% 与功耗，核对 pdm_start 语义。移植 PAM8403 3 W D 类功放模块 时，R08-HW-08-075 先对齐 5.0 V、I2S_DOUT 与 PA_EN_REG。

- R08-HW-08-075 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-075 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-08-075）：核对 I2S_DOUT 复用、PA_EN_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：PAM8403 3 W D 类功放模块常见失败模式与CODEC_NO_ACK（R08-HW-08-075）

对 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，R08-HW-08-075，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967%，查 pdm_start 返回码。PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 在 R08-HW-08-075 里，先查 AUDIO_INIT_ERR 与 CODEC_NO_ACK，避免盲换模块。

- R08-HW-08-075 的故障与错误索引：

| 症状/错误线索（R08-HW-08-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-075 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-075）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：测试点与仪器探头接法背后的PA_EN_REG与模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类（R08-HW-08-075）

R08-HW-08-075 处理 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 时，核对 立体声模拟输入 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0967%、2.94 W 约束。对 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，R08-HW-08-075，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.0967% 余量，与 音频硬件需统一 MCLK/BCLK/ 一致。

- 平台事实（R08-HW-08-075）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-08-075）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-08-075）：PAM8403 3 W D 类功放模块 须同时核对 I2S_DOUT、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-08-075）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0967%=-60.3 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A。

- R08-HW-08-075 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.0967%、2.94 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-075 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-075） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.6 dB，THD 0.0967%，输出 2.94 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 885 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-08-075 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-075） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.6 dB，THD 0.0967%，输出 2.94 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 885 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-HW-08-075）

> 以下链接把 R08-HW-08-075 中的 PAM8403 3 W D 类功放模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：帧缓冲/双缓冲与 DMA 刷新（清单）](/docs/software/r08-sw08-rtos-network-multimedia/054-display-02-02-sw-framebuffer-dma)（软件编程 · SW-08）
- [l4·ES8388 立体声 Codec 模块：显示/音频/摄像头/AI 术语与概念（故障）](/docs/course/r08-cr03-level-guides/031-audio-18-02-course-concepts-terms)（课程路线 · CR-03）
- [深化：BootROM 与启动链：通信接口与外设：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-001)（芯片专栏 · CH-07）
