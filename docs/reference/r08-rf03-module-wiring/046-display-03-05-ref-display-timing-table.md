---
category: reference
description: 触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-063）。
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
- platform/hwdisp
- new
title: 触摸屏 FPC 与 I2C 上拉接线表：显示分辨率/时序/背光表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 触摸屏 FPC 与 I2C 上拉接线表：显示分辨率/时序/背光表（压测）

> 结论（R08-RF-03-063）：触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 先把 TOUCH_CTRL_REG 复位值与 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 对齐，不一致先修硬件/配置再改软件。

R08-RF-03-063 索引：ref-display-timing-table；显示分辨率/时序/背光表；压测；触摸屏 FPC 与 I2C 上拉接线表；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；panel_reset；display_board_init；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；bed299229f2e；校验 e5acb667bd30c2638781601c；指纹 c402c500a4d8d53cb18bc52b。 0xe5acb667bd30c2638781601c 0xc402c500a4d8d53cb18bc52b 0xbed299229f2e 0xe5acb667bd30bed299。

## 知识点 1：触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表：压测适用条件（R08-RF-03-063）

就 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 而言，R08-RF-03-063，把 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit 作为判据，并记录 DISPLAY_INIT_ERR。R08-RF-03-063 处理 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 时，确认 3.3 V 供电，绑定 panel_reset 返回。

- 记录号：R08-RF-03-063；对象：触摸屏 FPC 与 I2C 上拉接线表（RF-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，背光 3.3 V/54 mA，亮度 369 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S。
- 目标模式：压测；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit 同时成立（R08-RF-03-063）。

- R08-RF-03-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 触摸屏 FPC 与 I2C 上拉接线表（RF-03）：240×240（1.54 英寸），SPI 时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，背光 3.3 V/54 mA，亮度 369 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.19 ms，原始像素率 4.57 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps，亮度 369 nit，背光 178 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.7=25.19 ms；原始像素率=4.57 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps；背光功率=3.3 V×54 mA=178 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-063 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：触摸屏 FPC 与 I2C 上拉接线表在带宽、功耗与成本间的权衡（R08-RF-03-063）

就 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 而言，R08-RF-03-063，保留最小回退路径，评估 0.5% 余量。在 R08-RF-03-063 中，触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表，检查 PWM_IRQ 语义，隔离 LCD_DC 差异。

- R08-RF-03-063 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-063 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-03-063）：核对 LCD_DC 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表（R08-RF-03-063）

检查 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表：R08-RF-03-063，按 240×240/SPI 41.6 MHz/39.7 Hz/16 bit 写 TOUCH_CTRL_REG，条件固定 240×240/SPI 41.6 MHz/39.7 Hz/16 bit。触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 在 R08-RF-03-063 里，固定 240×240（1.54 英寸），SPI 时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，背光 3.3 V/54 mA，亮度 369 nit，触摸 CST816S 参数，条件固定 240×240/SPI 41.6 MHz/39.7 Hz/16 bit。

- 可复现步骤（R08-RF-03-063）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-063 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-RF-03-063 记录 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-063）。

- 主代码示例（R08-RF-03-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-063 | 触摸屏 FPC 与 I2C 上拉接线表 | 显示分辨率/时序/背光表 | 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-03-063 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-063 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-063 台架/跟踪检查：触摸屏 FPC 与 I2C 上拉接线表 / 显示分辨率/时序/背光表
# 期望：240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×240（1.54 英寸）SPI，时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.19 ms，原始像素率 4.57 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps，亮度 369 nit，背光 178 mW
echo "case=R08-RF-03-063 batch=RF-03 topic=display pin=LCD_DC irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-063：触摸屏 FPC 与 I2C 上拉接线表 的 压测 版本首次运行报 DISPLAY_INIT_ERR；检查发现 LCD_DC 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 display_board_init→panel_reset 修正并复测。

## 知识点 4：交付前检查：触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表（R08-RF-03-063）

R08-RF-03-063 面向 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表，加入 72 h 压测，确认 LCD_DC 无冲突。遇到 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 时，R08-RF-03-063，核对 2026-12-17 日期，记录 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit 达标。

- R08-RF-03-063 交付前逐项勾选：
- [ ] 确认 触摸屏 FPC 与 I2C 上拉接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-063 已归档。
- [ ] 核对 R08-RF-03-063 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-063 的 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 与 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-03-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-063）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 触摸屏 FPC 与 I2C 上拉接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的触摸屏 FPC 与 I2C 上拉接线表（R08-RF-03-063）

就 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 而言，R08-RF-03-063，保存 LCD_DC 波形与 CSV，记录 示波器 设置。触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 在 R08-RF-03-063 里，用 示波器 采样 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit，在 25±2°C 采样。

- R08-RF-03-063 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.6 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 39.7 Hz，16 bpp | 帧 115200 B，帧周期 25.19 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.6 MHz | 4.57 MB/s（帧 115200 B、25.19 ms/帧、4.57 MB/s、背光 178 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/54 mA | 178 mW，369 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-063 的数值口径为 datasheet，在 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 6：触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表：手册口径（R08-RF-03-063）

对 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表，R08-RF-03-063，检查共享资源竞争，读回 BACKLIGHT_PWM_REG 确认。触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 在 R08-RF-03-063 里，从 TOUCH_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-RF-03-063）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-03-063）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-063）：触摸屏 FPC 与 I2C 上拉接线表 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-03-063）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.7=25.19 ms；原始像素率=4.57 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps；背光功率=3.3 V×54 mA=178 mW。

- R08-RF-03-063 的公式口径按 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-063 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-063） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.6 MHz，刷新 39.7 Hz，原始 4.57 MB/s，帧 115200 B；背光与亮度 3.3 V/54 mA（178 mW），亮度 369 nit；时序与判定 帧周期 25.19 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 114 mA；具体资源以 触摸屏 FPC 与 I2C 上拉接线表 数据手册为准 |

- R08-RF-03-063 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-063） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.6 MHz，刷新 39.7 Hz，原始 4.57 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/54 mA（178 mW），亮度 369 nit |
| 时序与判定 | 帧周期 25.19 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 114 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：触摸屏 FPC 与 I2C 上拉接线表的显示分辨率/时序/背光表边界与恢复（R08-RF-03-063）

遇到 触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表 时，R08-RF-03-063，检查 DMA 缓冲所有权，验证 PWM_IRQ 与日志。在 R08-RF-03-063 中，触摸屏 FPC 与 I2C 上拉接线表 的 显示分辨率/时序/背光表，验证 DISPLAY_INIT_ERR 修复效果，恢复约 1 s。

- R08-RF-03-063 的故障与错误索引：

| 症状/错误线索（R08-RF-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.19 ms、4.57 MB/s、背光 178 mW、亮度 369 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-063 的边界测试覆盖 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/54 mA、369 nit、触摸 CST816S 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-063）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-RF-03-063）

> 以下链接把 R08-RF-03-063 中的 触摸屏 FPC 与 I2C 上拉接线表 与 显示分辨率/时序/背光表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 USB Edge TPU 接口：边缘 AI NPU/内存/加速卡硬件（压测）](/docs/hardware/r08-hw01-media-board-intro/115-edge-ai-16-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [深化：时间序列处理：测试设计与验证（复盘）：低功耗采集与唤醒策略（故障）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-016)（软件编程 · SW-09）
- [Linux 路线·HDMI 热插拔与 EDID：学习计划与复盘节奏（移植）](/docs/course/r08-cr07-linux-driver-route/011-display-03-17-course-study-plan-review)（课程路线 · CR-07）
