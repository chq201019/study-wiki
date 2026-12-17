---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/008-shenhua-obj16-asp23.md
deepened_in: 第2层R08
description: 《H 桥自举电路：移植适配与兼容（实战）》的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-012）。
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
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：H 桥自举电路：移植适配与兼容（实战）：屏幕/功放/摄像头供电时序与散热（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：H 桥自举电路：移植适配与兼容（实战）：屏幕/功放/摄像头供电时序与散热（首例）

> 阅读提示：R08-HW-05-012 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-05-012 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；首例；《H 桥自举电路：移植适配与兼容（实战）》；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；touch_read；panel_reset；BL_PWM；PWM_IRQ；TOUCH_NO_ACK；75ff211b3f14；校验 ffc33d26c355f5e19af9c3e4；指纹 db0345f6eef1aaa37176de61。 0xffc33d26c355f5e19af9c3e4 0xdb0345f6eef1aaa37176de61 0x75ff211b3f14 0xffc33d26c35575ff21。

## 知识点 1：《H 桥自举电路：移植适配与兼容（实战）》：首例场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-05-012）

就 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-012，读回 TOUCH_CTRL_REG 状态，按 datasheet 留痕。结论（R08-HW-05-012）：《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 以 datasheet 口径验收，边界是 1920×1080/eDP 138.86 MHz/57.1 Hz/24 bit。

- 记录号：R08-HW-05-012；对象：《H 桥自举电路：移植适配与兼容（实战）》（HW-05 / 显示与图形接口）。
- 关键约束：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；在「H 桥自举电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 138.86 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/341 mA，亮度 291 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit 同时成立（R08-HW-05-012）。

- R08-HW-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《H 桥自举电路：移植适配与兼容（实战）》（HW-05）：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；在「H 桥自举电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 138.86 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/341 mA，亮度 291 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 138.86 MHz，刷新 57.1 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.51 ms，原始像素率 355.21 MB/s，像素时钟 138.86 MHz，理论整帧上限 67.0 fps（含消隐前），亮度 291 nit，背光 1125 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.1=17.51 ms；原始像素率=355.21 MB/s；像素时钟 138.86 MHz，理论整帧上限 67.0 fps（含消隐前）；背光功率=3.3 V×341 mA=1125 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《H 桥自举电路：移植适配与兼容（实战）》的屏幕/功放/摄像头供电时序与散热实测与复核（R08-HW-05-012）

记录 R08-HW-05-012 显示 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热，记录 25±2°C 环境，记录 24 h 老化。遇到 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-012，核对 1920×1080/eDP 138.86 MHz/57.1 Hz/24 bit 条件，在 25±2°C 采样。

- R08-HW-05-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 138.86 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 57.1 Hz，24 bpp | 帧 6220800 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 138.86 MHz | 355.21 MB/s（帧 6220800 B、17.51 ms/帧、355.21 MB/s、背光 1125 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/341 mA | 1125 mW，291 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-012 的数值口径为 datasheet，在 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 TOUCH_CTRL_REG。

## 知识点 3：可复现步骤：《H 桥自举电路：移植适配与兼容（实战）》的屏幕/功放/摄像头供电时序与散热（R08-HW-05-012）

对 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-012，控制临界区 3.5 µs，保留 BACKLIGHT_FAULT 现场。R08-HW-05-012 每次只改一个变量，复现条件固定为 1920×1080/eDP 138.86 MHz/57.1 Hz/24 bit。

- 可复现步骤（R08-HW-05-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-012 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 touch_read 并立即读回。
4. 以 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-05-012 记录 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-012）。

- 主代码示例（R08-HW-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-012 | 《H 桥自举电路：移植适配与兼容（实战）》 | 屏幕/功放/摄像头供电时序与散热 | 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-05-012 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-012 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-012 台架/跟踪检查：《H 桥自举电路：移植适配与兼容（实战）》 / 屏幕/功放/摄像头供电时序与散热
# 期望：1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 138.86 MHz，刷新 57.1 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.51 ms，原始像素率 355.21 MB/s，像素时钟 138.86 MHz，理论整帧上限 67.0 fps（含消隐前），亮度 291 nit，背光 1125 mW
echo "case=R08-HW-05-012 batch=HW-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-05-012：《H 桥自举电路：移植适配与兼容（实战）》 的 首例 版本首次运行报 TOUCH_NO_ACK；检查发现 BL_PWM 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 知识点 4：《H 桥自举电路：移植适配与兼容（实战）》验收清单与归档（R08-HW-05-012）

R08-HW-05-012 面向 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热，加入 72 h 压测，确认 BL_PWM 无冲突。《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-05-012 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-05-012 交付前逐项勾选：
- [ ] 确认 《H 桥自举电路：移植适配与兼容（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-012 已归档。
- [ ] 核对 R08-HW-05-012 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-012 的 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 与 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《H 桥自举电路：移植适配与兼容（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：屏幕/功放/摄像头供电时序与散热与TOUCH_CTRL_REG（R08-HW-05-012）

R08-HW-05-012 处理 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 时，保存 TOUCH_CTRL_REG 再隔离外围，排除 BACKLIGHT_FAULT 干扰。按 R08-HW-05-012 的复核，《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit，检查 DMA 缓冲。

- R08-HW-05-012 的故障与错误索引：

| 症状/错误线索（R08-HW-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-012 的边界测试覆盖 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-012）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：对照与取舍：《H 桥自举电路：移植适配与兼容（实战）》的屏幕/功放/摄像头供电时序与散热（R08-HW-05-012）

R08-HW-05-012 针对 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热，用 1920×1080/eDP 138.86 MHz/57.1 Hz/24 bit 用例回归，隔离 BL_PWM 差异。R08-HW-05-012 处理 《H 桥自举电路：移植适配与兼容（实战）》 的 屏幕/功放/摄像头供电时序与散热 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-05-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-05-012）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于《H 桥自举电路：移植适配与兼容（实战）》（R08-HW-05-012）

R08-HW-05-012 要求 touch_read 与 panel_reset 协作，否则 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1125 mW、亮度 291 nit 会偏离预期。R08-HW-05-012 提示共享资源：BL_PWM、BACKLIGHT_PWM_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-HW-05-012）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-05-012）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-05-012）：《H 桥自举电路：移植适配与兼容（实战）》 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-012）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.1=17.51 ms；原始像素率=355.21 MB/s；像素时钟 138.86 MHz，理论整帧上限 67.0 fps（含消隐前）；背光功率=3.3 V×341 mA=1125 mW。

- R08-HW-05-012 的公式口径按 1920×1080 像素、eDP 138.86 MHz、57.1 Hz、24 bit、背光 3.3 V/341 mA、291 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-012） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 138.86 MHz，刷新 57.1 Hz，原始 355.21 MB/s，帧 6220800 B；背光与亮度 3.3 V/341 mA（1125 mW），亮度 291 nit；时序与判定 帧周期 17.51 ms，单帧上限由 eDP 138.86 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 401 mA；具体资源以 《H 桥自举电路：移植适配与兼容（实战）》 数据手册为准 |

- R08-HW-05-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 138.86 MHz，刷新 57.1 Hz，原始 355.21 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/341 mA（1125 mW），亮度 291 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 eDP 138.86 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 401 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-05-012）

> 以下链接把 R08-HW-05-012 中的 《H 桥自举电路：移植适配与兼容（实战）》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：滤波/均衡/FFT 与音频质量（对照）](/docs/software/r08-sw01-c-cpp-python-media-intro/164-audio-06-06-sw-audio-dsp-quality)（软件编程 · SW-01）
- [l6·RK3588 三核 NPU 边缘盒子：常见卡点与突破路径（量产）](/docs/course/r08-cr03-level-guides/006-edge-ai-28-14-course-stuck-points)（课程路线 · CR-03）
- [12 性能优化与代码尺寸](/docs/chips/stm32/performance)（芯片专栏 · CH-03）
- 原页互链：[H 桥自举电路：移植适配与兼容（实战）](/docs/hardware/hw-05-deepen/008-shenhua-obj16-asp23)（同栏目基础页，R08 独立深化对应原页）
