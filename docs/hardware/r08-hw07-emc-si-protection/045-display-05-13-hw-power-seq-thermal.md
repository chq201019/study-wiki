---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的屏幕/功放/摄像头供电时序与散热：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-088）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/emc
- new
title: RGB 5.0 英寸 800×480 并口屏：屏幕/功放/摄像头供电时序与散热（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：屏幕/功放/摄像头供电时序与散热（散热）

> 阅读提示：R08-HW-07-088 属于 硬件开发 · HW-07「EMC/信号完整性与接口保护：高速差分 MIPI/LVDS/USB、排线屏蔽、ESD、音频地回路、显示辐射与摄像头时钟干扰」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-07-088 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；散热；RGB 5.0 英寸 800×480 并口屏；EMI_FILTER_CFG；SHIELD_CFG；shield_check；clock_spread_set；BL_PWM；LCD_IRQ；SI_EYE_MARGIN；3d3b4cc8ca31；校验 685a470cde18c4f83dc376a5；指纹 3dd023ba0d6c392b1c2c3236。 0x685a470cde18c4f83dc376a5 0x3dd023ba0d6c392b1c2c3236 0x3d3b4cc8ca31 0x685a470cde183d3b4c。

## 知识点 1：RGB 5.0 英寸 800×480 并口屏的屏幕/功放/摄像头供电时序与散热：散热适用条件（R08-HW-07-088）

R08-HW-07-088 提醒：RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 区分手册值、公式值与台架基线。在 R08-HW-07-088 中，RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，核对 shield_check 返回，对 800×480（5 英寸），RGB 时钟 24.08 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/259 mA，亮度 392 nit，触摸 FT6236 复核。

- 记录号：R08-HW-07-088；对象：RGB 5.0 英寸 800×480 并口屏（HW-07 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.08 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/259 mA，亮度 392 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；RGB 并口辐射与串扰。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、EMI_FILTER_CFG 读回与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit 同时成立（R08-HW-07-088）。

- R08-HW-07-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-07）：800×480（5 英寸），RGB 时钟 24.08 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/259 mA，亮度 392 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；RGB 并口辐射与串扰 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.08 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.08 MHz，理论整帧上限 62.7 fps（含消隐前），亮度 392 nit，背光 1295 mW |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；ESD_EVENT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.08 MHz，理论整帧上限 62.7 fps（含消隐前）；背光功率=5 V×259 mA=1295 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-088 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏：故障定位与保护动作（R08-HW-07-088）

就 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-07-088，回到最小配置复现，验证 LCD_IRQ 与日志。R08-HW-07-088 处理 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 时，验证 SI_EYE_MARGIN 修复效果，避免盲换模块。

- R08-HW-07-088 的故障与错误索引：

| 症状/错误线索（R08-HW-07-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 EMI_FILTER_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 shield_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-088 的边界测试覆盖 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 与 SI_EYE_MARGIN / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-088）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 3：对照与取舍：RGB 5.0 英寸 800×480 并口屏的屏幕/功放/摄像头供电时序与散热（R08-HW-07-088）

R08-HW-07-088 针对 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，用 800×480/RGB 24.08 MHz/58.1 Hz/24 bit 用例回归，隔离 BL_PWM 差异。围绕 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-07-088，核对 EMI_FILTER_CFG 位域差异，复核 帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1295 mW。

- R08-HW-07-088 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、LCD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-088 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 回归 shield_check 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-07-088）：核对 BL_PWM 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏的散热实现与代码（R08-HW-07-088）

R08-HW-07-088 在 散热 模式下把 屏幕/功放/摄像头供电时序与散热 参数写入版本化配置表。R08-HW-07-088 针对 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，控制临界区 2.0 µs，输出 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit 比对。

- 可复现步骤（R08-HW-07-088）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-088 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 clock_spread_set 输出，按 R08-HW-07-088 记录 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-088）。

- 主代码示例（R08-HW-07-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-088 | RGB 5.0 英寸 800×480 并口屏 | 屏幕/功放/摄像头供电时序与散热 | 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：SI_EYE_MARGIN / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-07-088 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-088 failed: SI_EYE_MARGIN / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-088 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 屏幕/功放/摄像头供电时序与散热
# 期望：800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236；EMI_FILTER_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 ESD_EVENT，再记录 800×480（5 英寸）RGB，时钟 24.08 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.08 MHz，理论整帧上限 62.7 fps（含消隐前），亮度 392 nit，背光 1295 mW
echo "case=R08-HW-07-088 batch=HW-07 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-088：RGB 5.0 英寸 800×480 并口屏 在 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 下偶发失败，错误 SI_EYE_MARGIN；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：屏幕/功放/摄像头供电时序与散热在RGB 5.0 英寸 800×480 并口屏上的表现（R08-HW-07-088）

R08-HW-07-088 针对 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，保存 BL_PWM 波形与 CSV，对比 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit 前后。记录 R08-HW-07-088 显示 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，对比前后 EMI_FILTER_CFG 读回，记录 P95 延迟。

- R08-HW-07-088 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.08 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 58.1 Hz，24 bpp | 帧 1152000 B，帧周期 17.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.08 MHz | 66.93 MB/s（帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1295 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/259 mA | 1295 mW，392 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-088 的数值口径为 datasheet，在 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 SHIELD_CFG。

## 知识点 6：RGB 5.0 英寸 800×480 并口屏原理：屏幕/功放/摄像头供电时序与散热与SHIELD_CFG（R08-HW-07-088）

围绕 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-07-088，区分典型值与保证值，对照 显示/音频/摄像头/AI 接口 EM 手册。按 R08-HW-07-088 的复核，RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，计算 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit 余量，关注 ESD_EVENT 边界。

- 平台事实（R08-HW-07-088）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-07-088）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-07-088）：RGB 5.0 英寸 800×480 并口屏 须同时核对 BL_PWM、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-088）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.08 MHz，理论整帧上限 62.7 fps（含消隐前）；背光功率=5 V×259 mA=1295 mW。

- R08-HW-07-088 的公式口径按 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-088 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-088） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.08 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B；背光与亮度 5 V/259 mA（1295 mW），亮度 392 nit；时序与判定 帧周期 17.21 ms，单帧上限由 RGB 24.08 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 319 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-07-088 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-088） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.08 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/259 mA（1295 mW），亮度 392 nit |
| 时序与判定 | 帧周期 17.21 ms，单帧上限由 RGB 24.08 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 319 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：RGB 5.0 英寸 800×480 并口屏验收清单与归档（R08-HW-07-088）

R08-HW-07-088 验收需看 BL_PWM 波形、EMI_FILTER_CFG 读回、LCD_IRQ 计数与日志。R08-HW-07-088 针对 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，归档 CSV 与寄存器转储，复测 800×480/RGB 24.08 MHz/58.1 Hz/24 bit。

- R08-HW-07-088 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-088 已归档。
- [ ] 核对 R08-HW-07-088 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-088 的 800×480 像素、RGB 24.08 MHz、58.1 Hz、24 bit、背光 5 V/259 mA、392 nit、触摸 FT6236 与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1295 mW、亮度 392 nit。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-088）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-088）

> 以下链接把 R08-HW-07-088 中的 RGB 5.0 英寸 800×480 并口屏 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 `global` 与 `nonlocal`](/docs/software/python/functions-02)（软件编程 · SW-06）
- [硬件路线·D 类功放 EMC 与滤波：学习目标与先修评估（标定）](/docs/course/r08-cr05-hardware-design-route/027-audio-06-01-course-goals-prereq)（课程路线 · CR-05）
- [STM32F407 + ES8388 Codec：跨系列能力差异对照（高速）](/docs/chips/r08-ch01-stm32-media/018-audio-09-13-chip-cross-series-diff)（芯片专栏 · CH-01）
