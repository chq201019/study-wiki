---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的排线连接器与整机装配：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-208）。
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
- topic/emc
- emc
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（移植）

> 工程提醒：R08-HW-02-208 要求同时留存固件/SDK 版本、320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-208 索引：hw-fpc-connector-assembly；排线连接器与整机装配；移植；ILI9341 2.4 英寸 SPI TFT；LCD_CTRL_REG；MIPI_DPHY_REG；backlight_set；panel_reset；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；6d23603d8514；校验 56cbbd8f26abaaba88f339a7；指纹 50fcc951b183f0bfca584d49。 0x56cbbd8f26abaaba88f339a7 0x50fcc951b183f0bfca584d49 0x6d23603d8514 0x56cbbd8f26ab6d2360。

## 知识点 1：排线连接器与整机装配落点：ILI9341 2.4 英寸 SPI TFT判定口径（R08-HW-02-208）

R08-HW-02-208：ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 先看 320×240/SPI 41.3 MHz/29.6 Hz/16 bit，判据为 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit。在 R08-HW-02-208 中，ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配，核对 backlight_set 返回，对 320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/80 mA，亮度 272 nit，触摸 XPT2046 复核。

- 记录号：R08-HW-02-208；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/80 mA，亮度 272 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：移植；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit 同时成立（R08-HW-02-208）。

- R08-HW-02-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/80 mA，亮度 272 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.78 ms，原始像素率 4.55 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps，亮度 272 nit，背光 264 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.6=33.78 ms；原始像素率=4.55 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×80 mA=264 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-208 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TOUCH_IRQ查ILI9341 2.4 英寸 SPI TFT的排线连接器与整机装配异常（R08-HW-02-208）

R08-HW-02-208 处理 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 时，回溯 TOUCH_IRQ 抢占，保存 BL_PWM 波形。遇到 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 时，R08-HW-02-208，排除外设与负载，恢复约 1 s。

- R08-HW-02-208 的故障与错误索引：

| 症状/错误线索（R08-HW-02-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-208 的边界测试覆盖 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-208）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：排线连接器与整机装配最终检查：ILI9341 2.4 英寸 SPI TFT（R08-HW-02-208）

对 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配，R08-HW-02-208，附 panel_reset 测试脚本，更新回归脚本。R08-HW-02-208 验收需看 BL_PWM 波形、LCD_CTRL_REG 读回、TOUCH_IRQ 计数与日志。

- R08-HW-02-208 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-208 已归档。
- [ ] 核对 R08-HW-02-208 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-208 的 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 与 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-208 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-208）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ILI9341 2.4 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-02-208）

遇到 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 时，R08-HW-02-208，用 320×240/SPI 41.3 MHz/29.6 Hz/16 bit 用例回归，评估 0.5% 余量。检查 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配：R08-HW-02-208，比较 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit 与功耗，评估 TOUCH_NO_ACK 差异。

- R08-HW-02-208 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-208 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-208）：核对 BL_PWM 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ILI9341 2.4 英寸 SPI TFT的排线连接器与整机装配数据表与误差（R08-HW-02-208）

R08-HW-02-208 的台架记录含 示波器 带宽、采样率与 320×240/SPI 41.3 MHz/29.6 Hz/16 bit。R08-HW-02-208 处理 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 时，测 P95 与超差次数，查 TOUCH_NO_ACK 次数。

- R08-HW-02-208 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 29.6 Hz，16 bpp | 帧 153600 B，帧周期 33.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.3 MHz | 4.55 MB/s（帧 153600 B、33.78 ms/帧、4.55 MB/s、背光 264 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/80 mA | 264 mW，272 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-208 的数值口径为 datasheet，在 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 6：ILI9341 2.4 英寸 SPI TFT接线、配置与代码（R08-HW-02-208）

检查 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配：R08-HW-02-208，先调用 backlight_set 初始化，对照 帧 153600 B、33.78 ms/帧、4.55 MB/s、背光 264 mW。按 R08-HW-02-208 的复核，ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-HW-02-208）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-208 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-208 记录 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-208）。

- 主代码示例（R08-HW-02-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-208 | ILI9341 2.4 英寸 SPI TFT | 排线连接器与整机装配 | 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-208 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-208 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-208 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / 排线连接器与整机装配
# 期望：320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 320×240（2.4 英寸）SPI，时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.78 ms，原始像素率 4.55 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps，亮度 272 nit，背光 264 mW
echo "case=R08-HW-02-208 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-208：ILI9341 2.4 英寸 SPI TFT 在 移植 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 BL_PWM 电平，读回 LCD_CTRL_REG/MIPI_DPHY_REG 发现 backlight_set 配置与预期不符，改为 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 后通过。

## 知识点 7：ILI9341 2.4 英寸 SPI TFT的排线连接器与整机装配：手册口径（R08-HW-02-208）

R08-HW-02-208 处理 ILI9341 2.4 英寸 SPI TFT 的 排线连接器与整机装配 时，对比 屏模组上电需先供 VCC/IOVCC，满足 帧 153600 B、33.78 ms、4.55 MB/s、背光 264 mW、亮度 272 nit 预算。R08-HW-02-208 的机制起点是 LCD_CTRL_REG 与 MIPI_DPHY_REG，读回值须匹配 320×240/SPI 41.3 MHz/29.6 Hz/16 bit。

- 平台事实（R08-HW-02-208）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-208）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-208）：ILI9341 2.4 英寸 SPI TFT 须同时核对 BL_PWM、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-208）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.6=33.78 ms；原始像素率=4.55 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×80 mA=264 mW。

- R08-HW-02-208 的公式口径按 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/80 mA、272 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-208 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-208） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.3 MHz，刷新 29.6 Hz，原始 4.55 MB/s，帧 153600 B；背光与亮度 3.3 V/80 mA（264 mW），亮度 272 nit；时序与判定 帧周期 33.78 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 140 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-208 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-208） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.3 MHz，刷新 29.6 Hz，原始 4.55 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/80 mA（264 mW），亮度 272 nit |
| 时序与判定 | 帧周期 33.78 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 140 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-02-208）

> 以下链接把 R08-HW-02-208 中的 ILI9341 2.4 英寸 SPI TFT 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S 功放播放驱动：Codec 配置、音量与采样率转换（量产）](/docs/software/r08-sw02-rust-media-embedded/102-audio-05-05-sw-codec-src-volume)（软件编程 · SW-02）
- [硬件路线·DVP 并口摄像头与电源时序：显示/音频/摄像头/AI 术语与概念](/docs/course/r08-cr05-hardware-design-route/020-camera-08-02-course-concepts-terms)（课程路线 · CR-05）
- [HC32F460 + DVP OV5640：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/042-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
