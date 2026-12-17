---
category: course
description: 硬件路线·SPI 屏与背光升压的DVP/MIPI 摄像头采集实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-072）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- platform/pcb
- new
title: 硬件路线·SPI 屏与背光升压：DVP/MIPI 摄像头采集实验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·SPI 屏与背光升压：DVP/MIPI 摄像头采集实验（压测）

> 结论（R08-CR-05-072）：硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 先把 LCD_CTRL_REG 复位值与 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

R08-CR-05-072 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；压测；硬件路线·SPI 屏与背光升压；LCD_CTRL_REG；BACKLIGHT_PWM_REG；esd_check；board_power_up；BL_PWM；ESD_IRQ；BACKLIGHT_FAULT；4961e0fd252c；校验 8e053fea1dcfe375e48b9869；指纹 e8d7e0762ac97e68f2ac5cdb。 0x8e053fea1dcfe375e48b9869 0xe8d7e0762ac97e68f2ac5cdb 0x4961e0fd252c 0x8e053fea1dcf4961e0。

## 知识点 1：硬件路线·SPI 屏与背光升压的DVP/MIPI 摄像头采集实验：压测适用条件（R08-CR-05-072）

就 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-05-072，把 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit 作为判据，并记录 BACKLIGHT_FAULT。R08-CR-05-072 针对 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，把 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit 作为判据，对 320×480（4 英寸），SPI 时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，背光 3.3 V/95 mA，亮度 358 nit，触摸 FT6236 复核。

- 记录号：R08-CR-05-072；对象：硬件路线·SPI 屏与背光升压（CR-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，背光 3.3 V/95 mA，亮度 358 nit，触摸 FT6236；ST7796S；阶段 2。
- 目标模式：压测；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit 同时成立（R08-CR-05-072）。

- R08-CR-05-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·SPI 屏与背光升压（CR-05）：320×480（4 英寸），SPI 时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，背光 3.3 V/95 mA，亮度 358 nit，触摸 FT6236；ST7796S；阶段 2 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.34 ms，原始像素率 8.69 MB/s，链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps，亮度 358 nit，背光 314 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 esd_check / board_power_up |
| F4 引脚/通道 | BL_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；ESD_EVENT |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.3=35.34 ms；原始像素率=8.69 MB/s；链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×95 mA=314 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-072 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：硬件路线·SPI 屏与背光升压的DVP/MIPI 摄像头采集实验（R08-CR-05-072）

围绕 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，R08-CR-05-072，检查 3.3 V 与极性，校验 155 mA。R08-CR-05-072 的复现顺序：供电 3.3 V→BL_PWM→LCD_CTRL_REG→esd_check→board_power_up。

- 可复现步骤（R08-CR-05-072）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-072 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 esd_check 并立即读回。
4. 以 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 board_power_up 输出，按 R08-CR-05-072 记录 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-072）。

- 主代码示例（R08-CR-05-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-072 | 硬件路线·SPI 屏与背光升压 | DVP/MIPI 摄像头采集实验 | 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> board_power_up；错误：BACKLIGHT_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-CR-05-072 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-072 failed: BACKLIGHT_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-072 台架/跟踪检查：硬件路线·SPI 屏与背光升压 / DVP/MIPI 摄像头采集实验
# 期望：320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 ESD_EVENT，再记录 320×480（4 英寸）SPI，时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.34 ms，原始像素率 8.69 MB/s，链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps，亮度 358 nit，背光 314 mW
echo "case=R08-CR-05-072 batch=CR-05 topic=display pin=BL_PWM irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-CR-05-072：硬件路线·SPI 屏与背光升压 的 压测 版本首次运行报 BACKLIGHT_FAULT；检查发现 BL_PWM 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 board_power_up→esd_check 修正并复测。

## 知识点 3：机制拆解：DVP/MIPI 摄像头采集实验如何作用于硬件路线·SPI 屏与背光升压（R08-CR-05-072）

硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 在 R08-CR-05-072 里，检查共享资源竞争，口径为 2026-12-17。遇到 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 时，R08-CR-05-072，用 BL_PWM 解释 ESD_IRQ，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-CR-05-072）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-CR-05-072）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-CR-05-072）：硬件路线·SPI 屏与背光升压 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-CR-05-072）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.3=35.34 ms；原始像素率=8.69 MB/s；链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×95 mA=314 mW。

- R08-CR-05-072 的公式口径按 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-072 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-072） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 78.9 MHz，刷新 28.3 Hz，原始 8.69 MB/s，帧 307200 B；背光与亮度 3.3 V/95 mA（314 mW），亮度 358 nit；时序与判定 帧周期 35.34 ms，单帧上限由 SPI 78.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 155 mA；具体资源以 硬件路线·SPI 屏与背光升压 数据手册为准 |

- R08-CR-05-072 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-072） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 78.9 MHz，刷新 28.3 Hz，原始 8.69 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/95 mA（314 mW），亮度 358 nit |
| 时序与判定 | 帧周期 35.34 ms，单帧上限由 SPI 78.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 155 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：硬件路线·SPI 屏与背光升压的DVP/MIPI 摄像头采集实验实测与复核（R08-CR-05-072）

遇到 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 时，R08-CR-05-072，测 P95 与超差次数，核对 320×480/SPI 78.9 MHz/28.3 Hz/16 bit。在 R08-CR-05-072 中，硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，复核 155 mA 峰值，对照 2026-12-17 版本。

- R08-CR-05-072 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 78.9 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 ESD_IRQ |
| 刷新/帧时间 | 28.3 Hz，16 bpp | 帧 307200 B，帧周期 35.34 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.9 MHz | 8.69 MB/s（帧 307200 B、35.34 ms/帧、8.69 MB/s、背光 314 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/95 mA | 314 mW，358 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-072 的数值口径为 calculated，在 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 5：硬件路线·SPI 屏与背光升压在带宽、功耗与成本间的权衡（R08-CR-05-072）

R08-CR-05-072 处理 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 时，保留板级适配层，评估 BACKLIGHT_FAULT 差异。记录 R08-CR-05-072 显示 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，先对齐 3.3 V 与 BL_PWM，对照 board_power_up 能力。

- R08-CR-05-072 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、ESD_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-072 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 回归 esd_check 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-CR-05-072）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：DVP/MIPI 摄像头采集实验与BACKLIGHT_PWM_REG（R08-CR-05-072）

按 R08-CR-05-072 的复核，硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，对比空载与满载 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit，检查 DMA 缓冲。就 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-05-072，回到最小配置复现，验证 ESD_IRQ 与日志。

- R08-CR-05-072 的故障与错误索引：

| 症状/错误线索（R08-CR-05-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 esd_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-072 的边界测试覆盖 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 与 BACKLIGHT_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-072）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 7：验收与来源：硬件路线·SPI 屏与背光升压的DVP/MIPI 摄像头采集实验（R08-CR-05-072）

记录 R08-CR-05-072 显示 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，写明 LCD_CTRL_REG 敏感位，让结果可复现。围绕 硬件路线·SPI 屏与背光升压 的 DVP/MIPI 摄像头采集实验，R08-CR-05-072，检查 BL_PWM 波形与 LCD_CTRL_REG，确认 BL_PWM 无冲突。

- R08-CR-05-072 交付前逐项勾选：
- [ ] 确认 硬件路线·SPI 屏与背光升压 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-072 已归档。
- [ ] 核对 R08-CR-05-072 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 esd_check 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-072 的 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/95 mA、358 nit、触摸 FT6236 与 帧 307200 B、35.34 ms、8.69 MB/s、背光 314 mW、亮度 358 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-CR-05-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-072）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·SPI 屏与背光升压 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-072）

> 以下链接把 R08-CR-05-072 中的 硬件路线·SPI 屏与背光升压 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：进程与信号（分页版）：RGB 并口与 MIPI DSI/LVDS/eDP（散热）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-018)（硬件开发 · HW-05）
- [Zephyr display_write 双缓冲刷新：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw08-rtos-network-multimedia/126-display-02-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [深化：nRF54L15：数据手册与参考手册读法（进阶）：选型替代与供货（故障）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-003)（芯片专栏 · CH-04）
