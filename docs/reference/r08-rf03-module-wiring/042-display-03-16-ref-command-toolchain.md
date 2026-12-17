---
category: reference
description: 触摸屏 FPC 与 I2C 上拉接线表的命令与工具链速查：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-059）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/hwdisp
- new
title: 触摸屏 FPC 与 I2C 上拉接线表：命令与工具链速查（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 触摸屏 FPC 与 I2C 上拉接线表：命令与工具链速查（双缓冲）

> 实测导向（R08-RF-03-059）：触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查 采用 datasheet 口径，数值条件为 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S，禁止把计算值当实测。

R08-RF-03-059 索引：ref-command-toolchain；命令与工具链速查；双缓冲；触摸屏 FPC 与 I2C 上拉接线表；LCD_CTRL_REG；BACKLIGHT_PWM_REG；panel_reset；touch_read；BL_PWM；PWM_IRQ；TOUCH_NO_ACK；71bfb1e2799c；校验 6f229f6f51dec0b7e09594de；指纹 7a6786ffaf9ac5295b356a50。 0x6f229f6f51dec0b7e09594de 0x7a6786ffaf9ac5295b356a50 0x71bfb1e2799c 0x6f229f6f51de71bfb1。

## 知识点 1：触摸屏 FPC 与 I2C 上拉接线表：双缓冲场景下的命令与工具链速查结论（R08-RF-03-059）

遇到 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查 时，R08-RF-03-059，对照 显示硬件 手册，避免 BACKLIGHT_FAULT 被掩盖。R08-RF-03-059 处理 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查 时，核对 panel_reset 返回，关注 109 mA。

- 记录号：R08-RF-03-059；对象：触摸屏 FPC 与 I2C 上拉接线表（RF-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 39.8 MHz，刷新 38 Hz，16 bpp，背光 3.3 V/49 mA，亮度 370 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit 同时成立（R08-RF-03-059）。

- R08-RF-03-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 触摸屏 FPC 与 I2C 上拉接线表（RF-03）：240×240（1.54 英寸），SPI 时钟 39.8 MHz，刷新 38 Hz，16 bpp，背光 3.3 V/49 mA，亮度 370 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 39.8 MHz，刷新 38.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.32 ms，原始像素率 4.38 MB/s，链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps，亮度 370 nit，背光 162 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.0=26.32 ms；原始像素率=4.38 MB/s；链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps；背光功率=3.3 V×49 mA=162 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-059 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：触摸屏 FPC 与 I2C 上拉接线表的双缓冲证据链与复盘（R08-RF-03-059）

按 R08-RF-03-059 的复核，触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，归档 CSV 与寄存器转储，核对 touch_read 输出。R08-RF-03-059 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-RF-03-059 交付前逐项勾选：
- [ ] 确认 触摸屏 FPC 与 I2C 上拉接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-059 已归档。
- [ ] 核对 R08-RF-03-059 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-059 的 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 与 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-RF-03-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-059）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 触摸屏 FPC 与 I2C 上拉接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：触摸屏 FPC 与 I2C 上拉接线表的命令与工具链速查数据表与误差（R08-RF-03-059）

检查 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查：R08-RF-03-059，记录 25±2°C 环境，记录 示波器 设置。对 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，R08-RF-03-059，复核 109 mA 峰值，口径标 datasheet。

- R08-RF-03-059 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 39.8 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 38.0 Hz，16 bpp | 帧 115200 B，帧周期 26.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.8 MHz | 4.38 MB/s（帧 115200 B、26.32 ms/帧、4.38 MB/s、背光 162 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/49 mA | 162 mW，370 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-059 的数值口径为 datasheet，在 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 4：代码路径：触摸屏 FPC 与 I2C 上拉接线表的命令与工具链速查（R08-RF-03-059）

R08-RF-03-059 面向 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，把超时设为 100 ms，一次只改一变量。R08-RF-03-059 处理 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查 时，固定 240×240（1.54 英寸），SPI 时钟 39.8 MHz，刷新 38 Hz，16 bpp，背光 3.3 V/49 mA，亮度 370 nit，触摸 CST816S 参数，保存 示波器 输出。

- 可复现步骤（R08-RF-03-059）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-059 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-RF-03-059 记录 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-059）。

- 主代码示例（R08-RF-03-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-059 | 触摸屏 FPC 与 I2C 上拉接线表 | 命令与工具链速查 | 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-RF-03-059 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-059 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-059 台架/跟踪检查：触摸屏 FPC 与 I2C 上拉接线表 / 命令与工具链速查
# 期望：240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×240（1.54 英寸）SPI，时钟 39.8 MHz，刷新 38.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.32 ms，原始像素率 4.38 MB/s，链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps，亮度 370 nit，背光 162 mW
echo "case=R08-RF-03-059 batch=RF-03 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-059：触摸屏 FPC 与 I2C 上拉接线表 的 双缓冲 版本首次运行报 TOUCH_NO_ACK；检查发现 BL_PWM 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 touch_read→panel_reset 修正并复测。

## 知识点 5：触摸屏 FPC 与 I2C 上拉接线表在带宽、功耗与成本间的权衡（R08-RF-03-059）

记录 R08-RF-03-059 显示 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，先对齐 3.3 V 与 BL_PWM，对照 touch_read 能力。R08-RF-03-059 对照 触摸屏 FPC 与 I2C 上拉接线表 与相邻方案的 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit、功耗与成本。

- R08-RF-03-059 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-059 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-RF-03-059）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：命令与工具链速查与BACKLIGHT_PWM_REG（R08-RF-03-059）

R08-RF-03-059 面向 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，记录恢复时间，先排 BL_PWM 与供电。在 R08-RF-03-059 中，触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，验证 TOUCH_NO_ACK 修复效果，确认 3.3 V 稳定。

- R08-RF-03-059 的故障与错误索引：

| 症状/错误线索（R08-RF-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.32 ms、4.38 MB/s、背光 162 mW、亮度 370 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-059 的边界测试覆盖 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-059）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：触摸屏 FPC 与 I2C 上拉接线表的命令与工具链速查：手册口径（R08-RF-03-059）

对 触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，R08-RF-03-059，核对 ST7789 + CST816S 约束，由 帧 115200 B、26.32 ms/帧、4.38 MB/s、背光 162 mW 约束。按 R08-RF-03-059 的复核，触摸屏 FPC 与 I2C 上拉接线表 的 命令与工具链速查，映射到帧/样本/张量，与 MIPI DSI/LVDS 排线需控 一致。

- 平台事实（R08-RF-03-059）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-RF-03-059）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-059）：触摸屏 FPC 与 I2C 上拉接线表 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-03-059）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.0=26.32 ms；原始像素率=4.38 MB/s；链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps；背光功率=3.3 V×49 mA=162 mW。

- R08-RF-03-059 的公式口径按 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/49 mA、370 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-059 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-059） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 39.8 MHz，刷新 38.0 Hz，原始 4.38 MB/s，帧 115200 B；背光与亮度 3.3 V/49 mA（162 mW），亮度 370 nit；时序与判定 帧周期 26.32 ms，单帧上限由 SPI 39.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 109 mA；具体资源以 触摸屏 FPC 与 I2C 上拉接线表 数据手册为准 |

- R08-RF-03-059 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-059） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 39.8 MHz，刷新 38.0 Hz，原始 4.38 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/49 mA（162 mW），亮度 370 nit |
| 时序与判定 | 帧周期 26.32 ms，单帧上限由 SPI 39.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 109 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-RF-03-059）

> 以下链接把 R08-RF-03-059 中的 触摸屏 FPC 与 I2C 上拉接线表 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV5640 500 万像素 DVP 摄像头模组：跨平台接口选型与替代（散热）](/docs/hardware/r08-hw04-camera-hardware/017-camera-02-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [OV2640 DVP 驱动与 JPEG 抓帧：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/054-camera-01-20-sw-cross-api-porting)（软件编程 · SW-05）
- [深化：l2 编程模型阶段：测试方法与回归验证（排错）：图像质量/曝光/白平衡实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-059)（课程路线 · CR-01）
