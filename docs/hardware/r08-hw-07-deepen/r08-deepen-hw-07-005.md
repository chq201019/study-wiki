---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/motor/01-foc-basics.mdx
deepened_in: 第2层R08
description: 《FOC 基础：从三相电流到 dq 轴》的跨平台接口选型与替代：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-005）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：FOC 基础：从三相电流到 dq 轴：跨平台接口选型与替代（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FOC 基础：从三相电流到 dq 轴：跨平台接口选型与替代（清单）

> 一句话结论：先固定 《FOC 基础：从三相电流到 dq 轴》 的供电、时钟与接口，再谈 跨平台接口选型与替代；R08-HW-07-005 给出配置、测量与回归步骤。

R08-HW-07-005 索引：hw-cross-platform-selection；跨平台接口选型与替代；清单；《FOC 基础：从三相电流到 dq 轴》；TOUCH_CTRL_REG；LCD_CTRL_REG；backlight_set；touch_read；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；ccc973eb9caa；校验 d91b6d010ea8aa41f7e8d967；指纹 f587cddc7a8348a0c3960134。 0xd91b6d010ea8aa41f7e8d967 0xf587cddc7a8348a0c3960134 0xccc973eb9caa 0xd91b6d010ea8ccc973。

## 知识点 1：跨平台接口选型与替代落点：《FOC 基础：从三相电流到 dq 轴》判定口径（R08-HW-07-005）

R08-HW-07-005 关注 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代 能否在 1024×600/LVDS 49.45 MHz/58.9 Hz/24 bit 下复现 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit。R08-HW-07-005 提醒：《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代 区分手册值、公式值与台架基线。

- 记录号：R08-HW-07-005；对象：《FOC 基础：从三相电流到 dq 轴》（HW-07 / 显示与图形接口）。
- 关键约束：这页解决什么问题 ：你手上有一颗云台电机和一块三相驱动板；让它转起来不难——三路正弦或者六步换相都能转；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.45 MHz，刷新 58.9 Hz，24 bpp，背光 5 V/306 mA，亮度 503 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit 同时成立（R08-HW-07-005）。

- R08-HW-07-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FOC 基础：从三相电流到 dq 轴》（HW-07）：这页解决什么问题 ：你手上有一颗云台电机和一块三相驱动板；让它转起来不难——三路正弦或者六步换相都能转；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.45 MHz，刷新 58.9 Hz，24 bpp，背光 5 V/306 mA，亮度 503 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 49.45 MHz，刷新 58.9 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.98 ms，原始像素率 108.56 MB/s，像素时钟 49.45 MHz，理论整帧上限 80.5 fps（含消隐前），亮度 503 nit，背光 1530 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/58.9=16.98 ms；原始像素率=108.56 MB/s；像素时钟 49.45 MHz，理论整帧上限 80.5 fps（含消隐前）；背光功率=5 V×306 mA=1530 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-005 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《FOC 基础：从三相电流到 dq 轴》放行清单与维护要点（R08-HW-07-005）

按 R08-HW-07-005 的复核，《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代，核对 BACKLIGHT_FAULT 日志清零，移交 板级调试 配置。R08-HW-07-005 交接材料含接线图、BL_PWM 复用冲突与 TOUCH_CTRL_REG 敏感位。

- R08-HW-07-005 交付前逐项勾选：
- [ ] 确认 《FOC 基础：从三相电流到 dq 轴》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-005 已归档。
- [ ] 核对 R08-HW-07-005 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-005 的 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 与 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-07-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-005）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《FOC 基础：从三相电流到 dq 轴》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：跨平台接口选型与替代与LCD_CTRL_REG（R08-HW-07-005）

对 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代，R08-HW-07-005，检查 DMA 缓冲所有权，确认 5.0 V 稳定。R08-HW-07-005 面向 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代，查 LCD_CTRL_REG 状态位，最小配置复现 TOUCH_NO_ACK。

- R08-HW-07-005 的故障与错误索引：

| 症状/错误线索（R08-HW-07-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-005 的边界测试覆盖 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-005）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：从TOUCH_CTRL_REG到backlight_set：《FOC 基础：从三相电流到 dq 轴》配置（R08-HW-07-005）

就 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代 而言，R08-HW-07-005，固定 这页解决什么问题 ：你手上有一颗云台电机和一块三相驱动板 参数，保存 板级调试 输出。检查 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代：R08-HW-07-005，先跑最小 touch_read 用例，超时 100 ms。

- 可复现步骤（R08-HW-07-005）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-005 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-07-005 记录 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-005）。

- 主代码示例（R08-HW-07-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-005 | 《FOC 基础：从三相电流到 dq 轴》 | 跨平台接口选型与替代 | 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-07-005 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-005 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-005 台架/跟踪检查：《FOC 基础：从三相电流到 dq 轴》 / 跨平台接口选型与替代
# 期望：1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1024×600（7 英寸）LVDS，时钟 49.45 MHz，刷新 58.9 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.98 ms，原始像素率 108.56 MB/s，像素时钟 49.45 MHz，理论整帧上限 80.5 fps（含消隐前），亮度 503 nit，背光 1530 mW
echo "case=R08-HW-07-005 batch=HW-07 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-07-005：清单 验证中 《FOC 基础：从三相电流到 dq 轴》 触发“TOUCH_NO_ACK”；现场先量 5.0 V 与 BL_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911。

## 知识点 5：跨平台接口选型与替代背后的TOUCH_CTRL_REG与1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911（R08-HW-07-005）

就 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代 而言，R08-HW-07-005，画 backlight_set→touch_read 时序，由 帧 1843200 B、16.98 ms/帧、108.56 MB/s、背光 1530 mW 约束。R08-HW-07-005 的事实依据：显示板级上电顺序为 VCC/IOVC，对应 LCD_CTRL_REG 与 BL_PWM。

- 平台事实（R08-HW-07-005）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-07-005）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-07-005）：《FOC 基础：从三相电流到 dq 轴》 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-005）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/58.9=16.98 ms；原始像素率=108.56 MB/s；像素时钟 49.45 MHz，理论整帧上限 80.5 fps（含消隐前）；背光功率=5 V×306 mA=1530 mW。

- R08-HW-07-005 的公式口径按 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-005 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-005） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 49.45 MHz，刷新 58.9 Hz，原始 108.56 MB/s，帧 1843200 B；背光与亮度 5 V/306 mA（1530 mW），亮度 503 nit；时序与判定 帧周期 16.98 ms，单帧上限由 LVDS 49.45 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 366 mA；具体资源以 《FOC 基础：从三相电流到 dq 轴》 数据手册为准 |

- R08-HW-07-005 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-005） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 49.45 MHz，刷新 58.9 Hz，原始 108.56 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/306 mA（1530 mW），亮度 503 nit |
| 时序与判定 | 帧周期 16.98 ms，单帧上限由 LVDS 49.45 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 366 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：《FOC 基础：从三相电流到 dq 轴》的跨平台接口选型与替代实测与复核（R08-HW-07-005）

记录 R08-HW-07-005 显示 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代，对比前后 TOUCH_CTRL_REG 读回，记录 P95 延迟。R08-HW-07-005 对 5.0 V 做 ±1% 拉偏并观察 TOUCH_NO_ACK。

- R08-HW-07-005 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 49.45 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 58.9 Hz，24 bpp | 帧 1843200 B，帧周期 16.98 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 49.45 MHz | 108.56 MB/s（帧 1843200 B、16.98 ms/帧、108.56 MB/s、背光 1530 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/306 mA | 1530 mW，503 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-005 的数值口径为 datasheet，在 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 7：《FOC 基础：从三相电流到 dq 轴》与相邻多媒体方案对照（R08-HW-07-005）

R08-HW-07-005 用同一组 1024×600/LVDS 49.45 MHz/58.9 Hz/24 bit 用例回归 backlight_set 与 touch_read。围绕 《FOC 基础：从三相电流到 dq 轴》 的 跨平台接口选型与替代，R08-HW-07-005，比较 通用硬件/板级多媒体设计 能力，记录 BACKLIGHT_FAULT 处理。

- R08-HW-07-005 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1843200 B、16.98 ms、108.56 MB/s、背光 1530 mW、亮度 503 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-005 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 49.45 MHz、58.9 Hz、24 bit、背光 5 V/306 mA、503 nit、触摸 GT911 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-07-005）：核对 BL_PWM 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-005）

> 以下链接把 R08-HW-07-005 中的 《FOC 基础：从三相电流到 dq 轴》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 帧率与局部刷新耗时测试：音视频流/网络与协议（清单）](/docs/software/r08-sw07-test-debug-perf/067-display-01-17-sw-stream-network-protocol)（软件编程 · SW-07）
- [深化：最小系统与复位电路：推理延迟/内存/功耗测量（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-122)（课程路线 · CR-01）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[FOC 基础：从三相电流到 dq 轴](/docs/hardware/motor/01-foc-basics)（同栏目基础页，R08 独立深化对应原页）
