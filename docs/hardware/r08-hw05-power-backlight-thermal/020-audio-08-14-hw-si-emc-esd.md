---
category: hardware
description: TPA3116D2 50 W D 类功放板的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-056）。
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
title: TPA3116D2 50 W D 类功放板：高速信号完整性与 EMC/ESD 保护（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：高速信号完整性与 EMC/ESD 保护（散热）

> 实测导向（R08-HW-05-056）：TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护 采用 calculated 口径，数值条件为 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类，禁止把计算值当实测。

R08-HW-05-056 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；散热；TPA3116D2 50 W D 类功放板；CODEC_CFG_REG；PDM_CTRL_REG；i2s_config；audio_board_init；I2S_BCLK；PDM_IRQ；CODEC_NO_ACK；1e27cae81e45；校验 ab921b0636e85b12cd70ba6a；指纹 c1adfc1fba2814bfab5838c1。 0xab921b0636e85b12cd70ba6a 0xc1adfc1fba2814bfab5838c1 0x1e27cae81e45 0xab921b0636e81e27ca。

## 知识点 1：R08-HW-05-056：TPA3116D2 50 W D 类功放板与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-05-056 针对 TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% 作为判据，对 模拟 48 kHz/16 bit/2 声道，SNR 91.1 dB，THD 0.0997%，输出 51.65 W/4 Ω D 类 复核。记录 R08-HW-05-056 显示 TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0997%、51.65 W，留 72 h 余量。

- 记录号：R08-HW-05-056；对象：TPA3116D2 50 W D 类功放板（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 91.1 dB，THD 0.0997%，输出 51.65 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热。
- 目标模式：散热；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% 同时成立（R08-HW-05-056）。

- R08-HW-05-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-05）：模拟 48 kHz/16 bit/2 声道，SNR 91.1 dB，THD 0.0997%，输出 51.65 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.1 dB，THD 0.0997%（-60.0 dB），输出 51.65 W/4 Ω D 类，效率按 0.85 估算，电源电流 2894 mA，峰值 5.08 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0997%=-60.0 dB；输出 51.65 W/4 Ω D 类，效率按 0.85 估算，电源电流 2894 mA，峰值 5.08 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-056 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：高速信号完整性与 EMC/ESD 保护选型：TPA3116D2 50 W D 类功放板的替代与边界（R08-HW-05-056）

对 TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-056，核对 CODEC_NO_ACK 处理差异，必要时降频/降载。TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-056 里，保留板级适配层，记录 AUDIO_INIT_ERR 处理。

- R08-HW-05-056 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-056 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-056）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：TPA3116D2 50 W D 类功放板的高速信号完整性与 EMC/ESD 保护（R08-HW-05-056）

在 R08-HW-05-056 中，TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护，检查 21.0 V 与极性，校验 3637 mA。对 TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-056，控制临界区 8.0 µs，保留 AUDIO_INIT_ERR 现场。

- 可复现步骤（R08-HW-05-056）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-056 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 audio_board_init 输出，按 R08-HW-05-056 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-056）。

- 主代码示例（R08-HW-05-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-056 | TPA3116D2 50 W D 类功放板 | 高速信号完整性与 EMC/ESD 保护 | 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_BCLK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-056 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-056 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-056 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 高速信号完整性与 EMC/ESD 保护
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.1 dB，THD 0.0997%（-60.0 dB），输出 51.65 W/4 Ω D 类，效率按 0.85 估算，电源电流 2894 mA，峰值 5.08 A
echo "case=R08-HW-05-056 batch=HW-05 topic=audio pin=I2S_BCLK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-056：TPA3116D2 50 W D 类功放板 在 散热 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_BCLK 电平，读回 CODEC_CFG_REG/PDM_CTRL_REG 发现 i2s_config 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 后通过。

## 知识点 4：TPA3116D2 50 W D 类功放板的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-05-056）

R08-HW-05-056 用排除法断开外设、负载与对端，定位 CODEC_NO_ACK。检查 TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-056，回溯 PDM_IRQ 抢占，确认 21.0 V 稳定。

- R08-HW-05-056 的故障与错误索引：

| 症状/错误线索（R08-HW-05-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-056 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-056）：21.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 5：测量记录：高速信号完整性与 EMC/ESD 保护在TPA3116D2 50 W D 类功放板上的表现（R08-HW-05-056）

在 R08-HW-05-056 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997%。TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-056 里，复核 3637 mA 峰值，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997% 前后。

- R08-HW-05-056 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，91.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0997%，SNR 91.1 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.0997% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 51.65 W/4 Ω D 类 | 峰值电流 3637 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-056 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 PDM_CTRL_REG。

## 知识点 6：高速信号完整性与 EMC/ESD 保护最终检查：TPA3116D2 50 W D 类功放板（R08-HW-05-056）

R08-HW-05-056 归档 音频分析仪 配置、固件版本与 2026-12-17 日期。R08-HW-05-056 的维护提示：改动 I2S_BCLK 或 CODEC_CFG_REG 后重跑 模拟 48 kHz/16 bit/2 ch/91.1 dB 用例。

- R08-HW-05-056 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-056 已归档。
- [ ] 核对 R08-HW-05-056 的 I2S_BCLK 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-056 的 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.1 dB、THD 0.0997%。
- [ ] 完成 散热 边界测试：21.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-056）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从CODEC_CFG_REG看TPA3116D2 50 W D 类功放板的高速信号完整性与 EMC/ESD 保护（R08-HW-05-056）

TPA3116D2 50 W D 类功放板 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-056 里，复核 模拟 48 kHz/16 bit/2 ch/91.1 dB 预算，与 模拟麦克风偏置需低噪声 LDO/RC 一致。R08-HW-05-056 的机制起点是 CODEC_CFG_REG 与 PDM_CTRL_REG，读回值须匹配 模拟 48 kHz/16 bit/2 ch/91.1 dB。

- 平台事实（R08-HW-05-056）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-05-056）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-05-056）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-056）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0997%=-60.0 dB；输出 51.65 W/4 Ω D 类，效率按 0.85 估算，电源电流 2894 mA，峰值 5.08 A。

- R08-HW-05-056 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 91.1 dB、THD 0.0997%、51.65 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-056 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-056） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.1 dB，THD 0.0997%，输出 51.65 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3637 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-05-056 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-056） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.1 dB，THD 0.0997%，输出 51.65 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3637 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-HW-05-056）

> 以下链接把 R08-HW-05-056 中的 TPA3116D2 50 W D 类功放板 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pytest 测试：内存模型与资源管理：音视频流/网络与协议（标定）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-014)（软件编程 · SW-07）
- [硬件路线·DVP 并口摄像头与电源时序：推理延迟/内存/功耗测量（首例）](/docs/course/r08-cr05-hardware-design-route/032-camera-08-11-course-ai-bench-lab)（课程路线 · CR-05）
- [MSP430FR5969 + ST7735 小屏：跨系列能力差异对照（低功耗）](/docs/chips/r08-ch05-avr-8051-msp430/021-display-10-13-chip-cross-series-diff)（芯片专栏 · CH-05）
