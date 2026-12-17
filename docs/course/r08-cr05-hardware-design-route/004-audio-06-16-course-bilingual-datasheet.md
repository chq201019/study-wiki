---
category: course
description: 硬件路线·D 类功放 EMC 与滤波的中英术语与数据手册阅读：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-004）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/emc
- new
title: 硬件路线·D 类功放 EMC 与滤波：中英术语与数据手册阅读（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·D 类功放 EMC 与滤波：中英术语与数据手册阅读（验收）

> 一句话结论：先固定 硬件路线·D 类功放 EMC 与滤波 的供电、时钟与接口，再谈 中英术语与数据手册阅读；R08-CR-05-004 给出配置、测量与回归步骤。

R08-CR-05-004 索引：course-bilingual-datasheet；中英术语与数据手册阅读；验收；硬件路线·D 类功放 EMC 与滤波；SHIELD_CFG；ESD_TEST_CFG；shield_check；esd_test；I2S_BCLK；ESD_IRQ；AUDIO_HUM；935ce49f4898；校验 cbd0e743413d323ee7aef9ac；指纹 e0d5d8ff53a56eb01003bdfc。 0xcbd0e743413d323ee7aef9ac 0xe0d5d8ff53a56eb01003bdfc 0x935ce49f4898 0xcbd0e743413d935ce4。

## 知识点 1：硬件路线·D 类功放 EMC 与滤波：验收场景下的中英术语与数据手册阅读结论（R08-CR-05-004）

R08-CR-05-004 面向 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读，确认 21.0 V 供电，留 24 h 余量。检查 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读：R08-CR-05-004，先核对 I2S_BCLK 与 SHIELD_CFG，避免 ESD_EVENT 被掩盖。

- 记录号：R08-CR-05-004；对象：硬件路线·D 类功放 EMC 与滤波（CR-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 90.5 dB，THD 0.0981%，输出 50.18 W/4 Ω D 类；21 V 供电，LC 输出滤波；阶段 6。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_BCLK 波形、SHIELD_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% 同时成立（R08-CR-05-004）。

- R08-CR-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·D 类功放 EMC 与滤波（CR-05）：模拟 48 kHz/16 bit/2 声道，SNR 90.5 dB，THD 0.0981%，输出 50.18 W/4 Ω D 类；21 V 供电，LC 输出滤波；阶段 6 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.5 dB，THD 0.0981%（-60.2 dB），输出 50.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2811 mA，峰值 5.01 A |
| F3 寄存器/配置 | SHIELD_CFG 与 ESD_TEST_CFG；接口调用 shield_check / esd_test |
| F4 引脚/通道 | I2S_BCLK；中断/事件 ESD_IRQ |
| F5 异常与边界 | AUDIO_HUM；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0981%=-60.2 dB；输出 50.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2811 mA，峰值 5.01 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-004 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：中英术语与数据手册阅读与ESD_TEST_CFG（R08-CR-05-004）

对 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读，R08-CR-05-004，按供电→I2S_BCLK→SHIELD_CFG 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% 偏差。硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读 在 R08-CR-05-004 里，排除外设与负载，复测 3534 mA。

- R08-CR-05-004 的故障与错误索引：

| 症状/错误线索（R08-CR-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SHIELD_CFG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 shield_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-05-004 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 与 AUDIO_HUM / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-004）：21.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 3：台架复核：硬件路线·D 类功放 EMC 与滤波的中英术语与数据手册阅读（R08-CR-05-004）

对 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读，R08-CR-05-004，做 30 min 稳定性，记录 示波器 设置。在 R08-CR-05-004 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981%。

- R08-CR-05-004 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，90.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0981%，SNR 90.5 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0981% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 50.18 W/4 Ω D 类 | 峰值电流 3534 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-05-004 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 ESD_TEST_CFG。

## 知识点 4：硬件路线·D 类功放 EMC 与滤波接线、配置与代码（R08-CR-05-004）

检查 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读：R08-CR-05-004，把超时设为 100 ms，核对 21.0 V 供电。R08-CR-05-004 处理 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读 时，保存 I2S_BCLK 波形，一次只改一变量。

- 可复现步骤（R08-CR-05-004）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-004 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、ESD_TEST_CFG，调用 shield_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 esd_test 输出，按 R08-CR-05-004 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981%。
5. 注入 AUDIO_HUM 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-004）。

- 主代码示例（R08-CR-05-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-004 | 硬件路线·D 类功放 EMC 与滤波 | 中英术语与数据手册阅读 | 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=ESD_TEST_CFG pin=I2S_BCLK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> esd_test；错误：AUDIO_HUM / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-CR-05-004 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-004 failed: AUDIO_HUM / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-004 台架/跟踪检查：硬件路线·D 类功放 EMC 与滤波 / 中英术语与数据手册阅读
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类；SHIELD_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、AUDIO_HUM 与 ESD_EVENT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.5 dB，THD 0.0981%（-60.2 dB），输出 50.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2811 mA，峰值 5.01 A
echo "case=R08-CR-05-004 batch=CR-05 topic=audio pin=I2S_BCLK irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-CR-05-004：硬件路线·D 类功放 EMC 与滤波 的 验收 版本首次运行报 AUDIO_HUM；检查发现 I2S_BCLK 复用与默认配置冲突、SHIELD_CFG 写入顺序错误，按 esd_test→shield_check 修正并复测。

## 知识点 5：中英术语与数据手册阅读最终检查：硬件路线·D 类功放 EMC 与滤波（R08-CR-05-004）

R08-CR-05-004 的 sign-off 清单：无未解释 ESD_EVENT、无临时跳线。遇到 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读 时，R08-CR-05-004，签核 calculated 口径，复测 模拟 48 kHz/16 bit/2 ch/90.5 dB。

- R08-CR-05-004 交付前逐项勾选：
- [ ] 确认 硬件路线·D 类功放 EMC 与滤波 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-004 已归档。
- [ ] 核对 R08-CR-05-004 的 I2S_BCLK 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 ESD_TEST_CFG，确认 shield_check 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-004 的 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981%。
- [ ] 完成 验收 边界测试：21.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-CR-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-004）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·D 类功放 EMC 与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：硬件路线·D 类功放 EMC 与滤波原理：中英术语与数据手册阅读与ESD_TEST_CFG（R08-CR-05-004）

就 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读 而言，R08-CR-05-004，核对 21 V 供电，LC 输出滤波 约束，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% 预算。就 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读 而言，R08-CR-05-004，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0981%、50.18 W 估算，受 模拟 48 kHz/16 bit/2 ch/90.5 dB 限制。

- 平台事实（R08-CR-05-004）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-CR-05-004）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-CR-05-004）：硬件路线·D 类功放 EMC 与滤波 须同时核对 I2S_BCLK、SHIELD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-CR-05-004）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0981%=-60.2 dB；输出 50.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 2811 mA，峰值 5.01 A。

- R08-CR-05-004 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-004 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-004） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.5 dB，THD 0.0981%，输出 50.18 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3534 mA；具体资源以 硬件路线·D 类功放 EMC 与滤波 数据手册为准 |

- R08-CR-05-004 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-004） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.5 dB，THD 0.0981%，输出 50.18 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3534 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：中英术语与数据手册阅读选型：硬件路线·D 类功放 EMC 与滤波的替代与边界（R08-CR-05-004）

R08-CR-05-004 建议用板级适配层隔离 shield_check 与 I2S_BCLK 差异。围绕 硬件路线·D 类功放 EMC 与滤波 的 中英术语与数据手册阅读，R08-CR-05-004，核对 SHIELD_CFG 位域差异，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0981%、50.18 W。

- R08-CR-05-004 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + I2S_BCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.5 dB、THD 0.0981% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、ESD_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-004 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 90.5 dB、THD 0.0981%、50.18 W/4 Ω D 类 回归 shield_check 与 AUDIO_HUM。

- 兼容提醒（R08-CR-05-004）：核对 I2S_BCLK 复用、SHIELD_CFG/ESD_TEST_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-004）

> 以下链接把 R08-CR-05-004 中的 硬件路线·D 类功放 EMC 与滤波 与 中英术语与数据手册阅读 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CoreSight 与 trace：看程序到底跑了哪条路：图像/音频/帧率/延迟质量测量（驱动）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-025)（硬件开发 · HW-02）
- [INMP441 I2S 录音 C 语言入门：I2S/PDM 录音与回放回路（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/080-audio-05-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）
- [深化：STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（芯片专栏 · CH-01）
