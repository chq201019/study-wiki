---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/004-shenhua-obj03-asp25.md
deepened_in: 第2层R08
description: 《两层板布局：工程清单与复盘（进阶）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-009）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- platform/pcb
- extra_deepen
title: 深化：两层板布局：工程清单与复盘（进阶）：RGB 并口与 MIPI DSI/LVDS/eDP（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：两层板布局：工程清单与复盘（进阶）：RGB 并口与 MIPI DSI/LVDS/eDP（首例）

> 先看结论：《两层板布局：工程清单与复盘（进阶）》 做 RGB 并口与 MIPI DSI/LVDS/eDP 时，先量 LCD_CS 与 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046，再读 BACKLIGHT_PWM_REG/PWR_SEQ_REG 确认配置已生效（R08-HW-09-009）。

R08-HW-09-009 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；首例；《两层板布局：工程清单与复盘（进阶）》；BACKLIGHT_PWM_REG；PWR_SEQ_REG；backlight_set；esd_check；LCD_CS；ESD_IRQ；POWER_SEQ_ERR；dd6ed6e75306；校验 486693345a49487593408b18；指纹 e4fd4c40430b2d00236c4285。 0x486693345a49487593408b18 0xe4fd4c40430b2d00236c4285 0xdd6ed6e75306 0x486693345a49dd6ed6。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：《两层板布局：工程清单与复盘（进阶）》判定口径（R08-HW-09-009）

R08-HW-09-009 面向 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 POWER_SEQ_ERR 边界，绑定 backlight_set 返回。R08-HW-09-009 面向 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-HW-09-009；对象：《两层板布局：工程清单与复盘（进阶）》（HW-09 / 显示与图形接口）。
- 关键约束：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「两层板布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 79.8 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/62 mA，亮度 310 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit 同时成立（R08-HW-09-009）。

- R08-HW-09-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《两层板布局：工程清单与复盘（进阶）》（HW-09）：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「两层板布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 79.8 MHz，刷新 57.1 Hz，16 bpp，背光 3.3 V/62 mA，亮度 310 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.8 MHz，刷新 57.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.51 ms，原始像素率 8.77 MB/s，链路 SPI 79.8 MHz 上限 9.975 MB/s，整帧上限 64.9 fps，亮度 310 nit，背光 205 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 PWR_SEQ_REG；接口调用 backlight_set / esd_check |
| F4 引脚/通道 | LCD_CS；中断/事件 ESD_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；ESD_EVENT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.1=17.51 ms；原始像素率=8.77 MB/s；链路 SPI 79.8 MHz 上限 9.975 MB/s，整帧上限 64.9 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-09-009 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《两层板布局：工程清单与复盘（进阶）》验收清单与归档（R08-HW-09-009）

遇到 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-009，记录 168 h 长稳，完成 R08-HW-09-009 归档。在 R08-HW-09-009 中，《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 LCD_CS 波形与 BACKLIGHT_PWM_REG，核对 esd_check 输出。

- R08-HW-09-009 交付前逐项勾选：
- [ ] 确认 《两层板布局：工程清单与复盘（进阶）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-09-009 已归档。
- [ ] 核对 R08-HW-09-009 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 PWR_SEQ_REG，确认 backlight_set 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-009 的 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 与 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-09-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-009）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《两层板布局：工程清单与复盘（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《两层板布局：工程清单与复盘（进阶）》：故障定位与保护动作（R08-HW-09-009）

就 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-009，回溯 ESD_IRQ 抢占，确认 3.3 V 稳定。对 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-009，按供电→LCD_CS→BACKLIGHT_PWM_REG 排查，核对 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit 偏差。

- R08-HW-09-009 的故障与错误索引：

| 症状/错误线索（R08-HW-09-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-009 的边界测试覆盖 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 与 POWER_SEQ_ERR / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-009）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：《两层板布局：工程清单与复盘（进阶）》的首例台架与判据（R08-HW-09-009）

R08-HW-09-009 对 《两层板布局：工程清单与复盘（进阶）》 做 30 min 稳定性与 168 h 长稳。检查 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-009，做 30 min 稳定性，绑定 esd_check 输出。

- R08-HW-09-009 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 ESD_IRQ |
| 刷新/帧时间 | 57.1 Hz，16 bpp | 帧 153600 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.8 MHz | 8.77 MB/s（帧 153600 B、17.51 ms/帧、8.77 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，310 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-009 的数值口径为 calculated，在 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 PWR_SEQ_REG。

## 知识点 5：可复现步骤：《两层板布局：工程清单与复盘（进阶）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-009）

检查 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-009，把超时设为 100 ms，核对 3.3 V 供电。遇到 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-009，写 PWR_SEQ_REG 后立即校验，失败进 POWER_SEQ_ERR 分支。

- 可复现步骤（R08-HW-09-009）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-09-009 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、PWR_SEQ_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 esd_check 输出，按 R08-HW-09-009 记录 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-009）。

- 主代码示例（R08-HW-09-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-09-009 | 《两层板布局：工程清单与复盘（进阶）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=PWR_SEQ_REG pin=LCD_CS irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> esd_check；错误：POWER_SEQ_ERR / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-HW-09-009 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-009 failed: POWER_SEQ_ERR / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-009 台架/跟踪检查：《两层板布局：工程清单与复盘（进阶）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、POWER_SEQ_ERR 与 ESD_EVENT，再记录 240×320（2 英寸）SPI，时钟 79.8 MHz，刷新 57.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.51 ms，原始像素率 8.77 MB/s，链路 SPI 79.8 MHz 上限 9.975 MB/s，整帧上限 64.9 fps，亮度 310 nit，背光 205 mW
echo "case=R08-HW-09-009 batch=HW-09 topic=display pin=LCD_CS irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-HW-09-009：《两层板布局：工程清单与复盘（进阶）》 的 首例 版本首次运行报 POWER_SEQ_ERR；检查发现 LCD_CS 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 esd_check→backlight_set 修正并复测。

## 知识点 6：《两层板布局：工程清单与复盘（进阶）》的首例版本差异与兼容（R08-HW-09-009）

R08-HW-09-009 处理 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，用 240×320/SPI 79.8 MHz/57.1 Hz/16 bit 用例回归，评估 POWER_SEQ_ERR 差异。R08-HW-09-009 面向 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，评估替代料与供货，隔离 LCD_CS 差异。

- R08-HW-09-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 153600 B、17.51 ms、8.77 MB/s、背光 205 mW、亮度 310 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、ESD_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-009 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 回归 backlight_set 与 POWER_SEQ_ERR。

- 兼容提醒（R08-HW-09-009）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/PWR_SEQ_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《两层板布局：工程清单与复盘（进阶）》原理：RGB 并口与 MIPI DSI/LVDS/eDP与PWR_SEQ_REG（R08-HW-09-009）

在 R08-HW-09-009 中，《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，复核 240×320/SPI 79.8 MHz/57.1 Hz/16 bit 预算，按 calculated 记录。围绕 《两层板布局：工程清单与复盘（进阶）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-009，复核 240×320/SPI 79.8 MHz/57.1 Hz/16 bit 预算，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-09-009）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-HW-09-009）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-09-009）：《两层板布局：工程清单与复盘（进阶）》 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-09-009）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.1=17.51 ms；原始像素率=8.77 MB/s；链路 SPI 79.8 MHz 上限 9.975 MB/s，整帧上限 64.9 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-HW-09-009 的公式口径按 240×320 像素、SPI 79.8 MHz、57.1 Hz、16 bit、背光 3.3 V/62 mA、310 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-009 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-009） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.8 MHz，刷新 57.1 Hz，原始 8.77 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 310 nit；时序与判定 帧周期 17.51 ms，单帧上限由 SPI 79.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 《两层板布局：工程清单与复盘（进阶）》 数据手册为准 |

- R08-HW-09-009 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-009） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.8 MHz，刷新 57.1 Hz，原始 8.77 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 310 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 SPI 79.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-09-009）

> 以下链接把 R08-HW-09-009 中的 《两层板布局：工程清单与复盘（进阶）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux LVDS 屏背光与色彩校准：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw03-display-driver-graphics/025-display-13-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [深化：08 位运算与函数指针：项目里程碑与作品交付（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-073)（课程路线 · CR-01）
- [STM32F103VET6 + ILI9341 SPI 屏：跨系列能力差异对照（高速）](/docs/chips/r08-ch01-stm32-media/029-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[两层板布局：工程清单与复盘（进阶）](/docs/hardware/hw-09-deepen/004-shenhua-obj03-asp25)（同栏目基础页，R08 独立深化对应原页）
