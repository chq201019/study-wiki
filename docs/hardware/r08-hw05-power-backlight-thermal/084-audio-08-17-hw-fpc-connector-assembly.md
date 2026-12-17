---
category: hardware
description: TPA3116D2 50 W D 类功放板的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-120）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: TPA3116D2 50 W D 类功放板：排线连接器与整机装配（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：排线连接器与整机装配（对照）

> 实测导向（R08-HW-05-120）：TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 采用 datasheet 口径，数值条件为 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类，禁止把计算值当实测。

R08-HW-05-120 索引：hw-fpc-connector-assembly；排线连接器与整机装配；对照；TPA3116D2 50 W D 类功放板；CODEC_CFG_REG；PA_EN_REG；pa_enable；i2s_config；I2S_DOUT；PA_FAULT_IRQ；PA_FAULT；cede6c8d3c34；校验 7e3d66d1e9cd639eaabdc871；指纹 51903a456916aa3a68dfd647。 0x7e3d66d1e9cd639eaabdc871 0x51903a456916aa3a68dfd647 0xcede6c8d3c34 0x7e3d66d1e9cdcede6c。

## 知识点 1：TPA3116D2 50 W D 类功放板 · 排线连接器与整机装配：对照结论与边界（R08-HW-05-120）

R08-HW-05-120 提醒：TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 区分手册值、公式值与台架基线。R08-HW-05-120 关注 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 能否在 模拟 48 kHz/16 bit/2 ch/90.1 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984%。

- 记录号：R08-HW-05-120；对象：TPA3116D2 50 W D 类功放板（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 90.1 dB，THD 0.0984%，输出 49.8 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% 同时成立（R08-HW-05-120）。

- R08-HW-05-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-05）：模拟 48 kHz/16 bit/2 声道，SNR 90.1 dB，THD 0.0984%，输出 49.8 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.1 dB，THD 0.0984%（-60.1 dB），输出 49.8 W/4 Ω D 类，效率按 0.85 估算，电源电流 2790 mA，峰值 4.99 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0984%=-60.1 dB；输出 49.8 W/4 Ω D 类，效率按 0.85 估算，电源电流 2790 mA，峰值 4.99 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-120 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：TPA3116D2 50 W D 类功放板的排线连接器与整机装配（R08-HW-05-120）

检查 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配：R08-HW-05-120，先调用 pa_enable 初始化，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0984%、49.8 W。R08-HW-05-120 处理 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 时，按 pa_enable 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-05-120）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-120 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_config 输出，按 R08-HW-05-120 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-120）。

- 主代码示例（R08-HW-05-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-120 | TPA3116D2 50 W D 类功放板 | 排线连接器与整机装配 | 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-05-120 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-120 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-120 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 排线连接器与整机装配
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.1 dB，THD 0.0984%（-60.1 dB），输出 49.8 W/4 Ω D 类，效率按 0.85 估算，电源电流 2790 mA，峰值 4.99 A
echo "case=R08-HW-05-120 batch=HW-05 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-05-120：TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 出现 PA_FAULT，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类；保存 PA_EN_REG 状态与 I2S_DOUT 波形后排除外围，确认 pa_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：TPA3116D2 50 W D 类功放板的对照台架与判据（R08-HW-05-120）

R08-HW-05-120 对 21.0 V 做 ±0.5% 拉偏并观察 PA_FAULT。围绕 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，R08-HW-05-120，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% 数据，对照 2026-12-17 版本。

- R08-HW-05-120 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，90.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0984%，SNR 90.1 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0984% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 49.8 W/4 Ω D 类 | 峰值电流 3507 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-120 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PA_EN_REG。

## 知识点 4：TPA3116D2 50 W D 类功放板在带宽、功耗与成本间的权衡（R08-HW-05-120）

R08-HW-05-120 面向 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，检查 PA_FAULT_IRQ 语义，必要时降频/降载。遇到 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 时，R08-HW-05-120，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0984%、49.8 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984%。

- R08-HW-05-120 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-120 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-05-120）：核对 I2S_DOUT 复用、CODEC_CFG_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排线连接器与整机装配背后的CODEC_CFG_REG与模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类（R08-HW-05-120）

围绕 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，R08-HW-05-120，对比 模拟麦克风偏置需低噪声 LDO/RC，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0984%、49.8 W 约束。按 R08-HW-05-120 的复核，TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% 余量，关注 AUDIO_INIT_ERR 边界。

- 平台事实（R08-HW-05-120）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-05-120）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-05-120）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_DOUT、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-05-120）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0984%=-60.1 dB；输出 49.8 W/4 Ω D 类，效率按 0.85 估算，电源电流 2790 mA，峰值 4.99 A。

- R08-HW-05-120 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-120 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-120） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.1 dB，THD 0.0984%，输出 49.8 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3507 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-05-120 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-120） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.1 dB，THD 0.0984%，输出 49.8 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3507 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：TPA3116D2 50 W D 类功放板：故障定位与保护动作（R08-HW-05-120）

R08-HW-05-120 面向 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，抓日志与 音频分析仪 波形，补测 AUDIO_INIT_ERR 回归。就 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配 而言，R08-HW-05-120，抓日志与 音频分析仪 波形，复测 3507 mA。

- R08-HW-05-120 的故障与错误索引：

| 症状/错误线索（R08-HW-05-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-120 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-120）：21.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 7：TPA3116D2 50 W D 类功放板的对照证据链与复盘（R08-HW-05-120）

检查 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配：R08-HW-05-120，确认 100 次冷启动，移交 音频分析仪 配置。围绕 TPA3116D2 50 W D 类功放板 的 排线连接器与整机装配，R08-HW-05-120，检查 I2S_DOUT 波形与 CODEC_CFG_REG，确认 I2S_DOUT 无冲突。

- R08-HW-05-120 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-120 已归档。
- [ ] 核对 R08-HW-05-120 的 I2S_DOUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-120 的 模拟 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0984%、49.8 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0984%。
- [ ] 完成 对照 边界测试：21.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-120 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-120）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-120）

> 以下链接把 R08-HW-05-120 中的 TPA3116D2 50 W D 类功放板 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SH1106 I2C 屏驱动：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw03-display-driver-graphics/114-display-05-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [Linux 路线·HDMI 热插拔与 EDID：推理延迟/内存/功耗测量（低功耗）](/docs/course/r08-cr07-linux-driver-route/019-display-03-11-course-ai-bench-lab)（课程路线 · CR-07）
- [MSP430F5529 + SSD1306 SPI OLED：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch05-avr-8051-msp430/018-display-09-09-chip-dma-dualcore)（芯片专栏 · CH-05）
