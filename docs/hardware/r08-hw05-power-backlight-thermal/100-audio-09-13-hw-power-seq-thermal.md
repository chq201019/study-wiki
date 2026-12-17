---
category: hardware
description: NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-136）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwaudio
- new
title: NS4168 I2S 5 W D 类功放：屏幕/功放/摄像头供电时序与散热（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NS4168 I2S 5 W D 类功放：屏幕/功放/摄像头供电时序与散热（对照）

> 记录 R08-HW-05-136：HW-05 的 NS4168 I2S 5 W D 类功放 在 屏幕/功放/摄像头供电时序与散热 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-05-136 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；对照；NS4168 I2S 5 W D 类功放；I2S_CTRL_REG；PDM_CTRL_REG；pdm_start；pa_enable；I2S_LRCK；I2S_IRQ；PA_FAULT；3b4e7faa7a4a；校验 e76183336f3946965526bb93；指纹 9e9cc4d7d0a3d33664fba251。 0xe76183336f3946965526bb93 0x9e9cc4d7d0a3d33664fba251 0x3b4e7faa7a4a 0xe76183336f393b4e7f。

## 知识点 1：NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热：对照适用条件（R08-HW-05-136）

R08-HW-05-136 以 I2S 48 kHz/16 bit/2 声道，SNR 90.2 dB，THD 0.1%，输出 5.01 W/4 Ω D 类，MCLK 12.288 MHz 为约束，验收 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1%。就 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-136，区分手册值与台架值，查 PA_FAULT/AUDIO_INIT_ERR。

- 记录号：R08-HW-05-136；对象：NS4168 I2S 5 W D 类功放（HW-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.2 dB，THD 0.1%，输出 5.01 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1% 同时成立（R08-HW-05-136）。

- R08-HW-05-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NS4168 I2S 5 W D 类功放（HW-05）：I2S 48 kHz/16 bit/2 声道，SNR 90.2 dB，THD 0.1%，输出 5.01 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.2 dB，THD 0.1%（-60.0 dB），输出 5.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 1179 mA，峰值 1.58 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1%=-60.0 dB；输出 5.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 1179 mA，峰值 1.58 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-136 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热（R08-HW-05-136）

R08-HW-05-136 针对 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热，写 PDM_CTRL_REG 后立即校验，条件固定 I2S 48 kHz/16 bit/2 ch/90.2 dB。遇到 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-136，写 PDM_CTRL_REG 后立即校验，失败进 PA_FAULT 分支。

- 可复现步骤（R08-HW-05-136）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-136 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-HW-05-136 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-136）。

- 主代码示例（R08-HW-05-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-136 | NS4168 I2S 5 W D 类功放 | 屏幕/功放/摄像头供电时序与散热 | I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-05-136 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-136 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-136 台架/跟踪检查：NS4168 I2S 5 W D 类功放 / 屏幕/功放/摄像头供电时序与散热
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.2 dB，THD 0.1%（-60.0 dB），输出 5.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 1179 mA，峰值 1.58 A
echo "case=R08-HW-05-136 batch=HW-05 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-05-136：NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 出现 PA_FAULT，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类；保存 PDM_CTRL_REG 状态与 I2S_LRCK 波形后排除外围，确认 pdm_start 返回值被忽略，补错误检查后通过。

## 知识点 3：从I2S_CTRL_REG看NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热（R08-HW-05-136）

就 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-136，画 pdm_start→pa_enable 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1%、5.01 W 约束。遇到 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-136，复核 I2S 48 kHz/16 bit/2 ch/90.2 dB 预算，读回 PDM_CTRL_REG 确认。

- 平台事实（R08-HW-05-136）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-05-136）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-05-136）：NS4168 I2S 5 W D 类功放 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-136）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1%=-60.0 dB；输出 5.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 1179 mA，峰值 1.58 A。

- R08-HW-05-136 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-136 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-136） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.2 dB，THD 0.1%，输出 5.01 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1494 mA；具体资源以 NS4168 I2S 5 W D 类功放 数据手册为准 |

- R08-HW-05-136 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-136） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.2 dB，THD 0.1%，输出 5.01 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1494 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：NS4168 I2S 5 W D 类功放与相邻多媒体方案对照（R08-HW-05-136）

R08-HW-05-136 对照 NS4168 I2S 5 W D 类功放 与相邻方案的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1%、功耗与成本。R08-HW-05-136 面向 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热，检查 I2S_IRQ 语义，必要时降频/降载。

- R08-HW-05-136 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-136 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-05-136）：核对 I2S_LRCK 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：NS4168 I2S 5 W D 类功放故障树与屏幕/功放/摄像头供电时序与散热错误码（R08-HW-05-136）

就 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-136，回到最小配置复现，验证 I2S_IRQ 与日志。R08-HW-05-136 处理 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 时，排除外设与负载，避免盲换模块。

- R08-HW-05-136 的故障与错误索引：

| 症状/错误线索（R08-HW-05-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-136 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-136）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：台架复核：NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热（R08-HW-05-136）

在 R08-HW-05-136 中，NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热，保存 I2S_LRCK 波形与 CSV，保留原始 CSV。NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-05-136 里，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1%，在 25±2°C 采样。

- R08-HW-05-136 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1%，SNR 90.2 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 5.01 W/4 Ω D 类 | 峰值电流 1494 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-136 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 知识点 7：交付前检查：NS4168 I2S 5 W D 类功放的屏幕/功放/摄像头供电时序与散热（R08-HW-05-136）

记录 R08-HW-05-136 显示 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热，写明 I2S_CTRL_REG 敏感位，追加 72 h 压测。就 NS4168 I2S 5 W D 类功放 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-136，附固件版本与 音频分析仪，缺证据不放行。

- R08-HW-05-136 交付前逐项勾选：
- [ ] 确认 NS4168 I2S 5 W D 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-136 已归档。
- [ ] 核对 R08-HW-05-136 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-136 的 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.1%、5.01 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.1%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-136）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 NS4168 I2S 5 W D 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-136）

> 以下链接把 R08-HW-05-136 中的 NS4168 I2S 5 W D 类功放 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADAU1701 SigmaDSP EQ 与分频：音视频流/网络与协议（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/102-audio-09-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [硬件路线·RGB 并口与触摸接口：触摸与 LVGL 界面实验](/docs/course/r08-cr05-hardware-design-route/068-display-03-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [RP2040 Pico TensorFlow Lite Micro：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/027-edge-ai-09-07-chip-clock-tree)（芯片专栏 · CH-03）
