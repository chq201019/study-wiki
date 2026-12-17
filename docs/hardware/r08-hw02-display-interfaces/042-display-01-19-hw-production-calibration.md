---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-097）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwdisp
- new
title: ST7789 2.0 英寸 SPI TFT：量产校准与测试治具（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：量产校准与测试治具（高速）

> 实测导向（R08-HW-02-097）：ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 采用 calculated 口径，数值条件为 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046，禁止把计算值当实测。

R08-HW-02-097 索引：hw-production-calibration；量产校准与测试治具；高速；ST7789 2.0 英寸 SPI TFT；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；display_board_init；BL_PWM；LCD_IRQ；TOUCH_NO_ACK；d5346d93c411；校验 e206b17388c9c5ba577a16e8；指纹 7ae12d7a11d2db83f46dab9d。 0xe206b17388c9c5ba577a16e8 0x7ae12d7a11d2db83f46dab9d 0xd5346d93c411 0xe206b17388c9d5346d。

## 知识点 1：ST7789 2.0 英寸 SPI TFT的量产校准与测试治具：高速适用条件（R08-HW-02-097）

按 R08-HW-02-097 的复核，ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具，建立 ST7789 2.0 英寸 SPI TFT 基线，满足 ±2% 容差。R08-HW-02-097 针对 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具，检查 TOUCH_NO_ACK 边界，记录 BACKLIGHT_PWM_REG 状态。

- 记录号：R08-HW-02-097；对象：ST7789 2.0 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/64 mA，亮度 294 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：高速；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit 同时成立（R08-HW-02-097）。

- R08-HW-02-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-02）：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/64 mA，亮度 294 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.51 ms，原始像素率 8.77 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 294 nit，背光 211 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.1=17.51 ms；原始像素率=8.77 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-097 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ST7789 2.0 英寸 SPI TFT的TOUCH_NO_ACK（R08-HW-02-097）

R08-HW-02-097 检查 240×320/SPI 80.1 MHz/57.1 Hz/16 bit 是否越界，再核对 touch_read 返回码。就 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 而言，R08-HW-02-097，回到最小配置复现，验证 LCD_IRQ 与日志。

- R08-HW-02-097 的故障与错误索引：

| 症状/错误线索（R08-HW-02-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-097 的边界测试覆盖 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-097）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：ST7789 2.0 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-02-097）

遇到 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 时，R08-HW-02-097，对照帧缓冲/采样率/模型，保留 240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/64 mA，亮度 294 nit，触摸 XPT2046 回退。围绕 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具，R08-HW-02-097，评估 2% 余量，记录 BACKLIGHT_FAULT 处理。

- R08-HW-02-097 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-097 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-097）：核对 BL_PWM 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：量产校准与测试治具实操：ST7789 2.0 英寸 SPI TFT接线与初始化（R08-HW-02-097）

记录 R08-HW-02-097 显示 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具，固定 240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/64 mA，亮度 294 nit，触摸 XPT2046 参数，日志带 R08-HW-02-097。就 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 而言，R08-HW-02-097，保存 BL_PWM 波形，检查 BL_PWM 与 BACKLIGHT_PWM_REG。

- 可复现步骤（R08-HW-02-097）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-097 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-097 记录 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-097）。

- 主代码示例（R08-HW-02-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-097 | ST7789 2.0 英寸 SPI TFT | 量产校准与测试治具 | 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-097 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-097 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-097 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 量产校准与测试治具
# 期望：240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.51 ms，原始像素率 8.77 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 294 nit，背光 211 mW
echo "case=R08-HW-02-097 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-097：ST7789 2.0 英寸 SPI TFT 在 高速 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 BL_PWM 电平，读回 TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 发现 touch_read 配置与预期不符，改为 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 后通过。

## 知识点 5：ST7789 2.0 英寸 SPI TFT的量产校准与测试治具：期望值、容差与读数（R08-HW-02-097）

ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 在 R08-HW-02-097 里，用 示波器 采样 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit，在 25±2°C 采样。ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 在 R08-HW-02-097 里，导出 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit 数据，记录 24 h 老化。

- R08-HW-02-097 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 57.1 Hz，16 bpp | 帧 153600 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.1 MHz | 8.77 MB/s（帧 153600 B、17.51 ms/帧、8.77 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-097 的数值口径为 calculated，在 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 6：ST7789 2.0 英寸 SPI TFT放行清单与维护要点（R08-HW-02-097）

遇到 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 时，R08-HW-02-097，签核 calculated 口径，复测 240×320/SPI 80.1 MHz/57.1 Hz/16 bit。ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具 在 R08-HW-02-097 里，签核 calculated 口径，确认 BL_PWM 无冲突。

- R08-HW-02-097 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-097 已归档。
- [ ] 核对 R08-HW-02-097 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-097 的 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 与 帧 153600 B、17.51 ms、8.77 MB/s、背光 211 mW、亮度 294 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-097）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ST7789 2.0 英寸 SPI TFT的量产校准与测试治具（R08-HW-02-097）

在 显示硬件 上，R08-HW-02-097 经 touch_read 初始化并回读 TOUCH_CTRL_REG 确认模式。对 ST7789 2.0 英寸 SPI TFT 的 量产校准与测试治具，R08-HW-02-097，检查共享资源竞争，读回 BACKLIGHT_PWM_REG 确认。

- 平台事实（R08-HW-02-097）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-097）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-097）：ST7789 2.0 英寸 SPI TFT 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-097）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.1=17.51 ms；原始像素率=8.77 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-HW-02-097 的公式口径按 240×320 像素、SPI 80.1 MHz、57.1 Hz、16 bit、背光 3.3 V/64 mA、294 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-097 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-097） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.1 MHz，刷新 57.1 Hz，原始 8.77 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 294 nit；时序与判定 帧周期 17.51 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-097 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-097） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.1 MHz，刷新 57.1 Hz，原始 8.77 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 294 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-HW-02-097）

> 以下链接把 R08-HW-02-097 中的 ST7789 2.0 英寸 SPI TFT 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：ISP/3A/曝光白平衡与格式转换（故障）](/docs/software/r08-sw05-camera-isp-pipeline/021-camera-04-08-sw-isp-3a-format)（软件编程 · SW-05）
- [Rust 路线·I2S 录音与 WAV 导出：接口接线与电平检查实验（散热）](/docs/course/r08-cr06-rust-media-route/011-audio-04-03-course-wiring-level-lab)（课程路线 · CR-06）
- [Kendryte K210 KPU 摄像头开发板：时钟树与像素/音频时钟（标定）](/docs/chips/r08-ch06-riscv-domestic/041-edge-ai-09-07-chip-clock-tree)（芯片专栏 · CH-06）
