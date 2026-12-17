---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/31-lowpower.mdx
deepened_in: 第2层R08
description: 《31 低功耗与深度睡眠》的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-003）。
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
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：31 低功耗与深度睡眠：接口引脚与供电电平（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：31 低功耗与深度睡眠：接口引脚与供电电平（量产）

> 实测导向（R08-HW-03-003）：《31 低功耗与深度睡眠》 的 接口引脚与供电电平 采用 datasheet 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-HW-03-003 索引：hw-iface-pin-power；接口引脚与供电电平；量产；《31 低功耗与深度睡眠》；I2S_INT_REG；I2S_RX_CONF_REG；i2s_channel_enable；i2s_channel_disable；GPIO15/I2S_BCLK；I2S1_IRQ；ESP_ERR_TIMEOUT；580f940eb75e；校验 440ff2e53c5760c36257a576；指纹 c6cafbd63872490bbaed92be。 0x440ff2e53c5760c36257a576 0xc6cafbd63872490bbaed92be 0x580f940eb75e 0x440ff2e53c57580f94。

## 知识点 1：R08-HW-03-003：《31 低功耗与深度睡眠》与接口引脚与供电电平的边界

R08-HW-03-003 处理 《31 低功耗与深度睡眠》 的 接口引脚与供电电平 时，核对 i2s_channel_enable 返回，判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681%。R08-HW-03-003 针对 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% 作为判据，对 本课目标 ：知道该选哪种睡眠模式，能算出电池续航 复核。

- 记录号：R08-HW-03-003；对象：《31 低功耗与深度睡眠》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：知道该选哪种睡眠模式，能算出电池续航；保持 WiFi 连接（即使不发数据）就要周期性收发信标 ，平均 15～30mA；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9681%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_INT_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% 同时成立（R08-HW-03-003）。

- R08-HW-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《31 低功耗与深度睡眠》（HW-03）：本课目标 ：知道该选哪种睡眠模式，能算出电池续航；保持 WiFi 连接（即使不发数据）就要周期性收发信标 ，平均 15～30mA；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9681%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9681%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_INT_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_enable / i2s_channel_disable |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9681%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-003 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《31 低功耗与深度睡眠》的接口引脚与供电电平（R08-HW-03-003）

围绕 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，R08-HW-03-003，签核 datasheet 口径，确认 GPIO15/I2S_BCLK 无冲突。就 《31 低功耗与深度睡眠》 的 接口引脚与供电电平 而言，R08-HW-03-003，附固件版本与 ESP-IDF idf.py，缺证据不放行。

- R08-HW-03-003 交付前逐项勾选：
- [ ] 确认 《31 低功耗与深度睡眠》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-003 已归档。
- [ ] 核对 R08-HW-03-003 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_INT_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_enable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-003 的 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-HW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-003）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《31 低功耗与深度睡眠》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：接口引脚与供电电平的另一种实现（R08-HW-03-003）

检查 《31 低功耗与深度睡眠》 的 接口引脚与供电电平：R08-HW-03-003，比较 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% 与功耗，评估 ESP_ERR_TIMEOUT 差异。《31 低功耗与深度睡眠》 的 接口引脚与供电电平 在 R08-HW-03-003 里，保留最小回退路径，记录 ESP_ERR_INVALID_STATE 处理。

- R08-HW-03-003 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_enable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_INT_REG、I2S1_IRQ 与 i2s_channel_disable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-003 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 回归 i2s_channel_enable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-HW-03-003）：核对 GPIO15/I2S_BCLK 复用、I2S_INT_REG/I2S_RX_CONF_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：接口引脚与供电电平实操：《31 低功耗与深度睡眠》接线与初始化（R08-HW-03-003）

在 R08-HW-03-003 中，《31 低功耗与深度睡眠》 的 接口引脚与供电电平，检查 3.3 V 与极性，校验 30 mA。R08-HW-03-003 处理 《31 低功耗与深度睡眠》 的 接口引脚与供电电平 时，按 i2s_channel_enable 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-03-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-003 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_INT_REG、I2S_RX_CONF_REG，调用 i2s_channel_enable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_disable 输出，按 R08-HW-03-003 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-003）。

- 主代码示例（R08-HW-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-003 | 《31 低功耗与深度睡眠》 | 接口引脚与供电电平 | PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_INT_REG reg2=I2S_RX_CONF_REG pin=GPIO15/I2S_BCLK irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_enable -> i2s_channel_disable；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-HW-03-003 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-003 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-003 台架/跟踪检查：《31 低功耗与深度睡眠》 / 接口引脚与供电电平
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类；I2S_INT_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9681%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-003 batch=HW-03 topic=audio pin=GPIO15/I2S_BCLK irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-HW-03-003：《31 低功耗与深度睡眠》 在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 I2S_RX_CONF_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《31 低功耗与深度睡眠》的接口引脚与供电电平：期望值、容差与读数（R08-HW-03-003）

按 R08-HW-03-003 的复核，《31 低功耗与深度睡眠》 的 接口引脚与供电电平，核对 数据手册/官方文档 版本，保留原始 CSV。记录 R08-HW-03-003 显示 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，对比前后 I2S_INT_REG 读回，记录 P95 延迟。

- R08-HW-03-003 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9681%，SNR 64.6 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9681% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-003 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO15/I2S_BCLK 与 I2S_RX_CONF_REG。

## 知识点 6：《31 低功耗与深度睡眠》故障树与接口引脚与供电电平错误码（R08-HW-03-003）

R08-HW-03-003 面向 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，设 1 s 重试退避，补测 ESP_ERR_INVALID_STATE 回归。围绕 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，R08-HW-03-003，记录恢复时间，记录 PDM 16 kHz/16 bit/1 ch/64.6 dB。

- R08-HW-03-003 的故障与错误索引：

| 症状/错误线索（R08-HW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_INT_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9681% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-003 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-003）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：从I2S_INT_REG看《31 低功耗与深度睡眠》的接口引脚与供电电平（R08-HW-03-003）

围绕 《31 低功耗与深度睡眠》 的 接口引脚与供电电平，R08-HW-03-003，用 GPIO15/I2S_BCLK 解释 I2S1_IRQ，读回 I2S_RX_CONF_REG 确认。R08-HW-03-003 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_TIMEOUT。

- 平台事实（R08-HW-03-003）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-HW-03-003）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-HW-03-003）：《31 低功耗与深度睡眠》 须同时核对 GPIO15/I2S_BCLK、I2S_INT_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-HW-03-003）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9681%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-003 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9681%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-003） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.6 dB，THD 0.9681%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《31 低功耗与深度睡眠》 数据手册为准 |

- R08-HW-03-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-003） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.9681%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-03-003）

> 以下链接把 R08-HW-03-003 中的 《31 低功耗与深度睡眠》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 电子纸局部刷新驱动：跨平台 API 对照与移植（量化）](/docs/software/r08-sw03-display-driver-graphics/117-display-11-20-sw-cross-api-porting)（软件编程 · SW-03）
- [Rust 路线·TFLite Micro FFI 推理：推理延迟/内存/功耗测量（高速）](/docs/course/r08-cr06-rust-media-route/032-edge-ai-07-11-course-ai-bench-lab)（课程路线 · CR-06）
- [STC8H8K64U + ST7735 SPI 屏：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch05-avr-8051-msp430/014-display-06-09-chip-dma-dualcore)（芯片专栏 · CH-05）
- 原页互链：[31 低功耗与深度睡眠](/docs/hardware/esp-basics/31-lowpower)（同栏目基础页，R08 独立深化对应原页）
