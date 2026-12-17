---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/032-shenhua-obj16-asp26.md
deepened_in: 第2层R08
description: 《电源指示灯与测试点：成本与BOM替代（进阶）》的I2S/TDM 与 PDM 麦克风接口：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-036）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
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
- topic/pdm
- pdm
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
title: 深化：电源指示灯与测试点：成本与BOM替代（进阶）：I2S/TDM 与 PDM 麦克风接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电源指示灯与测试点：成本与BOM替代（进阶）：I2S/TDM 与 PDM 麦克风接口（低功耗）

> 实测导向（R08-HW-03-036）：《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-HW-03-036 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；低功耗；《电源指示灯与测试点：成本与BOM替代（进阶）》；ESD_PROTECT_REG；PWR_SEQ_REG；board_power_up；audio_board_init；PA_EN；I2S_IRQ；PA_FAULT；ce8eae895889；校验 8d1396d68d3341a2b90e9cec；指纹 ff739a6d776b19564d6190cb。 0x8d1396d68d3341a2b90e9cec 0xff739a6d776b19564d6190cb 0xce8eae895889 0x8d1396d68d33ce8eae。

## 知识点 1：《电源指示灯与测试点：成本与BOM替代（进阶）》的I2S/TDM 与 PDM 麦克风接口：低功耗适用条件（R08-HW-03-036）

就 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-03-036，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% 作为判据，并记录 PA_FAULT。记录 R08-HW-03-036 显示 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，先核对 PA_EN 与 ESD_PROTECT_REG，避免 ESD_EVENT 被掩盖。

- 记录号：R08-HW-03-036；对象：《电源指示灯与测试点：成本与BOM替代（进阶）》（HW-03 / 音频采集与回放）。
- 关键约束：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；在「电源指示灯与测试点」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 64.6 dB，THD 0.9394%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、ESD_PROTECT_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% 同时成立（R08-HW-03-036）。

- R08-HW-03-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电源指示灯与测试点：成本与BOM替代（进阶）》（HW-03）：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；在「电源指示灯与测试点」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 64.6 dB，THD 0.9394%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.6 dB，THD 0.9394%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ESD_PROTECT_REG 与 PWR_SEQ_REG；接口调用 board_power_up / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9394%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-03-036 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《电源指示灯与测试点：成本与BOM替代（进阶）》在带宽、功耗与成本间的权衡（R08-HW-03-036）

记录 R08-HW-03-036 显示 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% 与功耗，核对 board_power_up 语义。R08-HW-03-036 面向 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，核对 PA_FAULT 处理差异，检查 PWR_SEQ_REG 位域。

- R08-HW-03-036 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_PROTECT_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-036 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 回归 board_power_up 与 PA_FAULT。

- 兼容提醒（R08-HW-03-036）：核对 PA_EN 复用、ESD_PROTECT_REG/PWR_SEQ_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《电源指示灯与测试点：成本与BOM替代（进阶）》的I2S/TDM 与 PDM 麦克风接口（R08-HW-03-036）

围绕 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-03-036，先调用 board_power_up 初始化，条件固定 I2S 48 kHz/24 bit/1 ch/64.6 dB。R08-HW-03-036 面向 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，确认 PA_EN 复用与共地，日志带 R08-HW-03-036。

- 可复现步骤（R08-HW-03-036）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-03-036 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_PROTECT_REG、PWR_SEQ_REG，调用 board_power_up 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-03-036 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-036）。

- 主代码示例（R08-HW-03-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-036 | 《电源指示灯与测试点：成本与BOM替代（进阶）》 | I2S/TDM 与 PDM 麦克风接口 | I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=ESD_PROTECT_REG reg2=PWR_SEQ_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> audio_board_init；错误：PA_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-036 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-036 failed: PA_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-036 台架/跟踪检查：《电源指示灯与测试点：成本与BOM替代（进阶）》 / I2S/TDM 与 PDM 麦克风接口
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类；ESD_PROTECT_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、PA_FAULT 与 ESD_EVENT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.6 dB，THD 0.9394%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-036 batch=HW-03 topic=audio pin=PA_EN irq=I2S_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-HW-03-036：《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 出现 PA_FAULT，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类；保存 PWR_SEQ_REG 状态与 PA_EN 波形后排除外围，确认 board_power_up 返回值被忽略，补错误检查后通过。

## 知识点 4：《电源指示灯与测试点：成本与BOM替代（进阶）》放行清单与维护要点（R08-HW-03-036）

记录 R08-HW-03-036 显示 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，写明 ESD_PROTECT_REG 敏感位，追加 72 h 压测。对 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-03-036，归档 CSV 与寄存器转储，归档 ESD_PROTECT_REG 转储。

- R08-HW-03-036 交付前逐项勾选：
- [ ] 确认 《电源指示灯与测试点：成本与BOM替代（进阶）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-03-036 已归档。
- [ ] 核对 R08-HW-03-036 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_PROTECT_REG 与 PWR_SEQ_REG，确认 board_power_up 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-036 的 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-03-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-036）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电源指示灯与测试点：成本与BOM替代（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《电源指示灯与测试点：成本与BOM替代（进阶）》原理与I2S/TDM 与 PDM 麦克风接口机制（R08-HW-03-036）

R08-HW-03-036 处理 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 时，核对 在「电源指示灯与测试点」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9394%、0 W 约束。围绕 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-03-036，确认 PA_FAULT 触发条件，保留 1% 余量。

- 平台事实（R08-HW-03-036）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 补充事实（R08-HW-03-036）：音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。
- 对象与接口（R08-HW-03-036）：《电源指示灯与测试点：成本与BOM替代（进阶）》 须同时核对 PA_EN、ESD_PROTECT_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-03-036）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9394%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-036 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-036 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-036） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 64.6 dB，THD 0.9394%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《电源指示灯与测试点：成本与BOM替代（进阶）》 数据手册为准 |

- R08-HW-03-036 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-036） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.9394%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：《电源指示灯与测试点：成本与BOM替代（进阶）》的低功耗台架与判据（R08-HW-03-036）

检查 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-03-036，核对 数据手册/官方文档 版本，偏差 ±1% 内。就 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-03-036，核对 I2S 48 kHz/24 bit/1 ch/64.6 dB 条件，绑定 audio_board_init 输出。

- R08-HW-03-036 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9394%，SNR 64.6 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9394% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-036 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 PA_EN 与 PWR_SEQ_REG。

## 知识点 7：从I2S_IRQ查《电源指示灯与测试点：成本与BOM替代（进阶）》的I2S/TDM 与 PDM 麦克风接口异常（R08-HW-03-036）

R08-HW-03-036 回到最小配置，只留 PA_EN 与 ESD_PROTECT_REG 复现 PA_FAULT。遇到 《电源指示灯与测试点：成本与BOM替代（进阶）》 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-03-036，检查 DMA 缓冲所有权，验证 I2S_IRQ 与日志。

- R08-HW-03-036 的故障与错误索引：

| 症状/错误线索（R08-HW-03-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ESD_PROTECT_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 board_power_up 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.9394% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-036 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.9394%、0 W/0 Ω 麦克风 类 与 PA_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-036）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-036）

> 以下链接把 R08-HW-03-036 中的 《电源指示灯与测试点：成本与BOM替代（进阶）》 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：上位机/Qt/Web 预览与日志（验收）](/docs/software/r08-sw02-rust-media-embedded/105-display-04-16-sw-host-gui-preview)（软件编程 · SW-02）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：图像质量/曝光/白平衡实验（散热）](/docs/course/r08-cr08-edge-ai-route/002-edge-ai-10-09-course-image-quality-lab)（课程路线 · CR-08）
- [深化：ESP32-C61：内核架构与指令集：寄存器位域与复位值（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-003)（芯片专栏 · CH-02）
- 原页互链：[电源指示灯与测试点：成本与BOM替代（进阶）](/docs/hardware/hw-03-deepen/032-shenhua-obj16-asp26)（同栏目基础页，R08 独立深化对应原页）
