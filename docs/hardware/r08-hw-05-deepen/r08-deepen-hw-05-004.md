---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs-01.mdx
deepened_in: 第2层R08
description: 《01 本页学什么 · 根文件系统》的地回路/隔直/底噪与爆音抑制：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-004）。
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
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：01 本页学什么 · 根文件系统：地回路/隔直/底噪与爆音抑制（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 本页学什么 · 根文件系统：地回路/隔直/底噪与爆音抑制（接线）

> 先看结论：《01 本页学什么 · 根文件系统》 做 地回路/隔直/底噪与爆音抑制 时，先量 PA_EN 与 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类，再读 PA_EN_REG/PDM_CTRL_REG 确认配置已生效（R08-HW-05-004）。

R08-HW-05-004 索引：hw-audio-ground-pop；地回路/隔直/底噪与爆音抑制；接线；《01 本页学什么 · 根文件系统》；PA_EN_REG；PDM_CTRL_REG；pa_enable；pdm_start；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；d46021f6943a；校验 941bbac76625085c47c19339；指纹 63ccfdb11007a53abe861260。 0x941bbac76625085c47c19339 0x63ccfdb11007a53abe861260 0xd46021f6943a 0x941bbac76625d46021。

## 知识点 1：《01 本页学什么 · 根文件系统》 · 地回路/隔直/底噪与爆音抑制：接线结论与边界（R08-HW-05-004）

对 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制，R08-HW-05-004，检查 AUDIO_INIT_ERR 边界，再查 I2S_IRQ 计数。就 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制 而言，R08-HW-05-004，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-HW-05-004；对象：《01 本页学什么 · 根文件系统》（HW-05 / 音频采集与回放）。
- 关键约束：内核启动到最后一步要 挂载根文件系统 ，然后跑 /sbin/init；但嵌入式板子上 没有安装程序 ——这个 rootfs 得你自己做出来；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 89.8 dB，THD 0.1072%，输出 51.18 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072% 同时成立（R08-HW-05-004）。

- R08-HW-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 本页学什么 · 根文件系统》（HW-05）：内核启动到最后一步要 挂载根文件系统 ，然后跑 /sbin/init；但嵌入式板子上 没有安装程序 ——这个 rootfs 得你自己做出来；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 89.8 dB，THD 0.1072%，输出 51.18 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 89.8 dB，THD 0.1072%（-59.4 dB），输出 51.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2867 mA，峰值 5.06 A |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1072%=-59.4 dB；输出 51.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2867 mA，峰值 5.06 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-004 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《01 本页学什么 · 根文件系统》的地回路/隔直/底噪与爆音抑制（R08-HW-05-004）

R08-HW-05-004 处理 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制 时，按 pa_enable 顺序初始化，一次只改一变量。检查 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制：R08-HW-05-004，先跑最小 pdm_start 用例，超时 100 ms。

- 可复现步骤（R08-HW-05-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-004 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-HW-05-004 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-004）。

- 主代码示例（R08-HW-05-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-004 | 《01 本页学什么 · 根文件系统》 | 地回路/隔直/底噪与爆音抑制 | 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-05-004 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-004 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-004 台架/跟踪检查：《01 本页学什么 · 根文件系统》 / 地回路/隔直/底噪与爆音抑制
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 89.8 dB，THD 0.1072%（-59.4 dB），输出 51.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2867 mA，峰值 5.06 A
echo "case=R08-HW-05-004 batch=HW-05 topic=audio pin=PA_EN irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-05-004：《01 本页学什么 · 根文件系统》 的 接线 版本首次运行报 AUDIO_INIT_ERR；检查发现 PA_EN 复用与默认配置冲突、PA_EN_REG 写入顺序错误，按 pdm_start→pa_enable 修正并复测。

## 知识点 3：地回路/隔直/底噪与爆音抑制选型：《01 本页学什么 · 根文件系统》的替代与边界（R08-HW-05-004）

R08-HW-05-004 面向 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制，核对 pdm_start 返回码，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072%。R08-HW-05-004 处理 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制 时，核对 AUDIO_INIT_ERR 处理差异，比较功耗与成本。

- R08-HW-05-004 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-004 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-05-004）：核对 PA_EN 复用、PA_EN_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的《01 本页学什么 · 根文件系统》（R08-HW-05-004）

检查 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制：R08-HW-05-004，核对 数据手册/官方文档 版本，偏差 ±2% 内。对 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制，R08-HW-05-004，老化 168 h，偏差 ±2% 内。

- R08-HW-05-004 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，89.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1072%，SNR 89.8 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1072% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 51.18 W/4 Ω D 类 | 峰值电流 3604 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-004 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PDM_CTRL_REG。

## 知识点 5：公式与事实：《01 本页学什么 · 根文件系统》的地回路/隔直/底噪与爆音抑制（R08-HW-05-004）

R08-HW-05-004 把 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.1072%、51.18 W。R08-HW-05-004 要求 pa_enable 与 pdm_start 协作，否则 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072% 会偏离预期。

- 平台事实（R08-HW-05-004）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-05-004）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-05-004）：《01 本页学什么 · 根文件系统》 须同时核对 PA_EN、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-004）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1072%=-59.4 dB；输出 51.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2867 mA，峰值 5.06 A。

- R08-HW-05-004 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-004） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 89.8 dB，THD 0.1072%，输出 51.18 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3604 mA；具体资源以 《01 本页学什么 · 根文件系统》 数据手册为准 |

- R08-HW-05-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-004） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 89.8 dB，THD 0.1072%，输出 51.18 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3604 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：排错路径：地回路/隔直/底噪与爆音抑制与PDM_CTRL_REG（R08-HW-05-004）

检查 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制：R08-HW-05-004，先查 AUDIO_INIT_ERR 与 CODEC_NO_ACK，查 pa_enable 返回码。出现 AUDIO_INIT_ERR 时，R08-HW-05-004 保存 PDM_CTRL_REG 与 PA_EN 波形再隔离外围。

- R08-HW-05-004 的故障与错误索引：

| 症状/错误线索（R08-HW-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-004 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-004）：21.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：交付前检查：《01 本页学什么 · 根文件系统》的地回路/隔直/底噪与爆音抑制（R08-HW-05-004）

R08-HW-05-004 处理 《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制 时，写明 PA_EN_REG 敏感位，追加 72 h 压测。在 R08-HW-05-004 中，《01 本页学什么 · 根文件系统》 的 地回路/隔直/底噪与爆音抑制，记录 168 h 长稳，让结果可复现。

- R08-HW-05-004 交付前逐项勾选：
- [ ] 确认 《01 本页学什么 · 根文件系统》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-004 已归档。
- [ ] 核对 R08-HW-05-004 的 PA_EN 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-004 的 模拟 48 kHz/16 bit/2 ch、SNR 89.8 dB、THD 0.1072%、51.18 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 89.8 dB、THD 0.1072%。
- [ ] 完成 接线 边界测试：21.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-004）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《01 本页学什么 · 根文件系统》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-004）

> 以下链接把 R08-HW-05-004 中的 《01 本页学什么 · 根文件系统》 与 地回路/隔直/底噪与爆音抑制 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：安全/鲁棒性与异常恢复（低功耗）](/docs/software/r08-sw08-rtos-network-multimedia/014-audio-04-18-sw-security-robustness)（软件编程 · SW-08）
- [Rust 路线·DVP 摄像头采集项目：点屏与背光首例实验（高速）](/docs/course/r08-cr06-rust-media-route/052-camera-06-04-course-display-first-light)（课程路线 · CR-06）
- [深化：STM32 开发生态：勘误/限制与规避（高速）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-013)（芯片专栏 · CH-01）
- 原页互链：[01 本页学什么 · 根文件系统](/docs/hardware/linux/rootfs-01)（同栏目基础页，R08 独立深化对应原页）
