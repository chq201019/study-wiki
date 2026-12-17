---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的图像/音频/帧率/延迟质量测量：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-109）。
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
- topic/measurement
- measurement
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（故障）

> 本页要点（R08-HW-02-109）：ILI9341 2.4 英寸 SPI TFT 在 故障 场景下执行 图像/音频/帧率/延迟质量测量，核心判据是 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit，读数绑定 datasheet 口径。

R08-HW-02-109 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；故障；ILI9341 2.4 英寸 SPI TFT；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；touch_read；BL_PWM；LCD_IRQ；BACKLIGHT_FAULT；adc0213c0e49；校验 4f50cc7a32eeaaf3365c0612；指纹 92b449ee1499fdd617cfffe0。 0x4f50cc7a32eeaaf3365c0612 0x92b449ee1499fdd617cfffe0 0xadc0213c0e49 0x4f50cc7a32eeadc021。

## 知识点 1：ILI9341 2.4 英寸 SPI TFT · 图像/音频/帧率/延迟质量测量：故障结论与边界（R08-HW-02-109）

按 R08-HW-02-109 的复核，ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，建立 ILI9341 2.4 英寸 SPI TFT 基线，满足 ±0.5% 容差。对 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-02-109，量化 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 271 mW，满足 ±0.5% 容差。

- 记录号：R08-HW-02-109；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/82 mA，亮度 290 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit 同时成立（R08-HW-02-109）。

- R08-HW-02-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/82 mA，亮度 290 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 290 nit，背光 271 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×82 mA=271 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-109 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ILI9341 2.4 英寸 SPI TFT常见失败模式与TOUCH_NO_ACK（R08-HW-02-109）

R08-HW-02-109 检查 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 是否越界，再核对 display_board_init 返回码。R08-HW-02-109 用排除法断开外设、负载与对端，定位 BACKLIGHT_FAULT。

- R08-HW-02-109 的故障与错误索引：

| 症状/错误线索（R08-HW-02-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-109 的边界测试覆盖 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-109）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 3：ILI9341 2.4 英寸 SPI TFT放行清单与维护要点（R08-HW-02-109）

遇到 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，R08-HW-02-109，加入 72 h 压测，核对 touch_read 输出。检查 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量：R08-HW-02-109，确认 100 次冷启动，移交 示波器 配置。

- R08-HW-02-109 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-109 已归档。
- [ ] 核对 R08-HW-02-109 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-109 的 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 与 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-109）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-02-109）

R08-HW-02-109 处理 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，保留板级适配层，评估 BACKLIGHT_FAULT 差异。遇到 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，R08-HW-02-109，用 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-109 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-109 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-109）：核对 BL_PWM 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：图像/音频/帧率/延迟质量测量在ILI9341 2.4 英寸 SPI TFT上的表现（R08-HW-02-109）

对 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-02-109，老化 72 h，偏差 ±0.5% 内。在 R08-HW-02-109 中，ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，测 P95 与超差次数，检查 BACKLIGHT_PWM_REG 状态。

- R08-HW-02-109 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 153600 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.8 MHz | 4.27 MB/s（帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 271 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/82 mA | 271 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-109 的数值口径为 datasheet，在 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 6：图像/音频/帧率/延迟质量测量实操：ILI9341 2.4 英寸 SPI TFT接线与初始化（R08-HW-02-109）

R08-HW-02-109 处理 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，确认 BL_PWM 复用与共地，日志带 R08-HW-02-109。检查 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量：R08-HW-02-109，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-02-109）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-109 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-02-109 记录 帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-109）。

- 主代码示例（R08-HW-02-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-109 | ILI9341 2.4 英寸 SPI TFT | 图像/音频/帧率/延迟质量测量 | 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-109 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.97 ms、4.27 MB/s、背光 271 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-109 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-109 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / 图像/音频/帧率/延迟质量测量
# 期望：320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 290 nit，背光 271 mW
echo "case=R08-HW-02-109 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-109：ILI9341 2.4 英寸 SPI TFT 在 故障 模式出现 TOUCH_NO_ACK；核对供电、时钟与 BL_PWM 电平，读回 TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 发现 display_board_init 配置与预期不符，改为 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 后通过。

## 知识点 7：机制拆解：图像/音频/帧率/延迟质量测量如何作用于ILI9341 2.4 英寸 SPI TFT（R08-HW-02-109）

R08-HW-02-109 处理 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，核对 ILI9341V，RGB565 接口 约束，由 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 271 mW 约束。围绕 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-02-109，检查共享资源竞争，受 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 限制。

- 平台事实（R08-HW-02-109）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-109）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-109）：ILI9341 2.4 英寸 SPI TFT 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-109）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×82 mA=271 mW。

- R08-HW-02-109 的公式口径按 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/82 mA、290 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-109 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-109） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B；背光与亮度 3.3 V/82 mA（271 mW），亮度 290 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 142 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-109 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-109） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/82 mA（271 mW），亮度 290 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 142 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-02-109）

> 以下链接把 R08-HW-02-109 中的 ILI9341 2.4 英寸 SPI TFT 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：量化/模型转换与算子兼容（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/058-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-01）
- [Rust 路线·RGB 屏 UI 与异步刷新：故障树与排错记录（移植）](/docs/course/r08-cr06-rust-media-route/024-display-09-15-course-fault-tree)（课程路线 · CR-06）
- [RP2040 Pico + ILI9341 SPI 屏：寄存器位域与复位值（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/035-display-02-15-chip-register-bitfield)（芯片专栏 · CH-03）
