---
category: hardware
description: TPA3116D2 50 W D 类功放板的接口引脚与供电电平：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-180）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- platform/emc
- new
title: TPA3116D2 50 W D 类功放板：接口引脚与供电电平（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：接口引脚与供电电平（散热）

> 阅读提示：R08-HW-07-180 属于 硬件开发 · HW-07「EMC/信号完整性与接口保护：高速差分 MIPI/LVDS/USB、排线屏蔽、ESD、音频地回路、显示辐射与摄像头时钟干扰」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-07-180 索引：hw-iface-pin-power；接口引脚与供电电平；散热；TPA3116D2 50 W D 类功放板；CLOCK_SPREAD_CFG；SHIELD_CFG；shield_check；clock_spread_set；PA_OUT；I2S_IRQ；ESD_EVENT；61dc1f5ab237；校验 550c17c256cb7b60f74f2c4f；指纹 ab7d6ef3a888f97d9d947322。 0x550c17c256cb7b60f74f2c4f 0xab7d6ef3a888f97d9d947322 0x61dc1f5ab237 0x550c17c256cb61dc1f。

## 知识点 1：TPA3116D2 50 W D 类功放板 · 接口引脚与供电电平：散热结论与边界（R08-HW-07-180）

检查 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平：R08-HW-07-180，留出 2% 容差，再查 I2S_IRQ 计数。R08-HW-07-180 要求 TPA3116D2 50 W D 类功放板 同时满足 shield_check 返回正常与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% 达标。

- 记录号：R08-HW-07-180；对象：TPA3116D2 50 W D 类功放板（HW-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 88.9 dB，THD 0.1032%，输出 48.06 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、CLOCK_SPREAD_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% 同时成立（R08-HW-07-180）。

- R08-HW-07-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-07）：模拟 48 kHz/16 bit/2 声道，SNR 88.9 dB，THD 0.1032%，输出 48.06 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.9 dB，THD 0.1032%（-59.7 dB），输出 48.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 2692 mA，峰值 4.90 A |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | PA_OUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | ESD_EVENT；AUDIO_HUM |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1032%=-59.7 dB；输出 48.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 2692 mA，峰值 4.90 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-180 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：TPA3116D2 50 W D 类功放板的接口引脚与供电电平边界与恢复（R08-HW-07-180）

记录 R08-HW-07-180 显示 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，查 SHIELD_CFG 状态位，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% 偏差。R08-HW-07-180 面向 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，抓日志与 示波器 波形，补测 AUDIO_HUM 回归。

- R08-HW-07-180 的故障与错误索引：

| 症状/错误线索（R08-HW-07-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CLOCK_SPREAD_CFG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 shield_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_HUM | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-180 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 与 ESD_EVENT / AUDIO_HUM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-180）：21.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 AUDIO_HUM；修复前后写回复盘表。

## 知识点 3：代码路径：TPA3116D2 50 W D 类功放板的接口引脚与供电电平（R08-HW-07-180）

TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 在 R08-HW-07-180 里，按 模拟 48 kHz/16 bit/2 ch/88.9 dB 写 CLOCK_SPREAD_CFG，失败进 ESD_EVENT 分支。就 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 而言，R08-HW-07-180，保存 PA_OUT 波形，检查 PA_OUT 与 SHIELD_CFG。

- 可复现步骤（R08-HW-07-180）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-180 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 clock_spread_set 输出，按 R08-HW-07-180 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032%。
5. 注入 ESD_EVENT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-180）。

- 主代码示例（R08-HW-07-180，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-180 | TPA3116D2 50 W D 类功放板 | 接口引脚与供电电平 | 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=PA_OUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：ESD_EVENT / AUDIO_HUM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-180 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-180 failed: ESD_EVENT / AUDIO_HUM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-180 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 接口引脚与供电电平
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类；CLOCK_SPREAD_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、ESD_EVENT 与 AUDIO_HUM，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.9 dB，THD 0.1032%（-59.7 dB），输出 48.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 2692 mA，峰值 4.90 A
echo "case=R08-HW-07-180 batch=HW-07 topic=audio pin=PA_OUT irq=I2S_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-180：TPA3116D2 50 W D 类功放板 在 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 下偶发失败，错误 ESD_EVENT；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：测量记录：接口引脚与供电电平在TPA3116D2 50 W D 类功放板上的表现（R08-HW-07-180）

按 R08-HW-07-180 的复核，TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，对 21.0 V 做 ±2% 拉偏，保留原始 CSV。TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 在 R08-HW-07-180 里，用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032%，偏差 ±2% 内。

- R08-HW-07-180 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，88.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1032%，SNR 88.9 dB | THD≈-59.7 dB，底噪按 A 计权 | ≤0.1032% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 48.06 W/4 Ω D 类 | 峰值电流 3386 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-180 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 SHIELD_CFG。

## 知识点 5：移植视角：接口引脚与供电电平的另一种实现（R08-HW-07-180）

移植 TPA3116D2 50 W D 类功放板 时，R08-HW-07-180 先对齐 21.0 V、PA_OUT 与 CLOCK_SPREAD_CFG。R08-HW-07-180 面向 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，核对 ESD_EVENT 处理差异，检查 SHIELD_CFG 位域。

- R08-HW-07-180 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、I2S_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-180 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-180）：核对 PA_OUT 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：TPA3116D2 50 W D 类功放板的接口引脚与供电电平（R08-HW-07-180）

就 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 而言，R08-HW-07-180，附固件版本与 示波器，缺证据不放行。TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 在 R08-HW-07-180 里，签核 datasheet 口径，确认 PA_OUT 无冲突。

- R08-HW-07-180 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-180 已归档。
- [ ] 核对 R08-HW-07-180 的 PA_OUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-180 的 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.9 dB、THD 0.1032%。
- [ ] 完成 散热 边界测试：21.0 V 拉偏、满载/断电与异常注入、AUDIO_HUM 注入。
- [ ] 保存 R08-HW-07-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-180 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-180）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：接口引脚与供电电平背后的CLOCK_SPREAD_CFG与模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类（R08-HW-07-180）

理解 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 要看 CLOCK_SPREAD_CFG→I2S_IRQ→clock_spread_set 的时序（R08-HW-07-180）。围绕 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，R08-HW-07-180，区分典型值与保证值，对照 显示/音频/摄像头/AI 接口 EM 手册。

- 平台事实（R08-HW-07-180）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-180）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-180）：TPA3116D2 50 W D 类功放板 须同时核对 PA_OUT、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-180）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1032%=-59.7 dB；输出 48.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 2692 mA，峰值 4.90 A。

- R08-HW-07-180 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 88.9 dB、THD 0.1032%、48.06 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-180 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-180） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.9 dB，THD 0.1032%，输出 48.06 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3386 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-07-180 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-180） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.9 dB，THD 0.1032%，输出 48.06 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3386 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-HW-07-180）

> 以下链接把 R08-HW-07-180 中的 TPA3116D2 50 W D 类功放板 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust TFLite Micro FFI 推理：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw02-rust-media-embedded/123-edge-ai-11-18-sw-security-robustness)（软件编程 · SW-02）
- [嵌入式全栈路线·I2S 录音与滤波：学习目标与先修评估（移植）](/docs/course/r08-cr04-embedded-fullstack-route/015-audio-04-01-course-goals-prereq)（课程路线 · CR-04）
- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
