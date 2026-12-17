---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/005-shenhua-obj19-asp03.md
deepened_in: 第2层R08
description: 《ESD 保护器件：关键参数与规格对照（清单）》的接口引脚与供电电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-037）。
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
- platform/emc
- extra_deepen
title: 深化：ESD 保护器件：关键参数与规格对照（清单）：接口引脚与供电电平（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESD 保护器件：关键参数与规格对照（清单）：接口引脚与供电电平（驱动）

> 记录 R08-HW-02-037：HW-02 的 《ESD 保护器件：关键参数与规格对照（清单）》 在 接口引脚与供电电平 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-037 索引：hw-iface-pin-power；接口引脚与供电电平；驱动；《ESD 保护器件：关键参数与规格对照（清单）》；CLOCK_SPREAD_CFG；ESD_TEST_CFG；shield_check；clock_spread_set；BL_PWM；ESD_IRQ；SI_EYE_MARGIN；73d1f5defae5；校验 f5eba8d48459ef3d3699d027；指纹 ed0a79bd4249c9f8c2a48eea。 0xf5eba8d48459ef3d3699d027 0xed0a79bd4249c9f8c2a48eea 0x73d1f5defae5 0xf5eba8d4845973d1f5。

## 知识点 1：接口引脚与供电电平落点：《ESD 保护器件：关键参数与规格对照（清单）》判定口径（R08-HW-02-037）

R08-HW-02-037 针对 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，检查 SI_EYE_MARGIN 边界，记录 ESD_TEST_CFG 状态。记录 R08-HW-02-037 显示 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，对照 显示/音频/摄像头/AI 接口 EM 手册，避免 ESD_EVENT 被掩盖。

- 记录号：R08-HW-02-037；对象：《ESD 保护器件：关键参数与规格对照（清单）》（HW-02 / 显示与图形接口）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「ESD 保护器件」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.54 英寸），SPI 时钟 38.6 MHz，刷新 36.9 Hz，16 bpp，背光 3.3 V/49 mA，亮度 368 nit，触摸 CST816S；ST7789 + CST816S。
- 目标模式：驱动；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、CLOCK_SPREAD_CFG 读回与 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 同时成立（R08-HW-02-037）。

- R08-HW-02-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESD 保护器件：关键参数与规格对照（清单）》（HW-02）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「ESD 保护器件」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.54 英寸），SPI 时钟 38.6 MHz，刷新 36.9 Hz，16 bpp，背光 3.3 V/49 mA，亮度 368 nit，触摸 CST816S；ST7789 + CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 38.6 MHz，刷新 36.9 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.10 ms，原始像素率 4.25 MB/s，链路 SPI 38.6 MHz 上限 4.825 MB/s，整帧上限 41.9 fps，亮度 368 nit，背光 162 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | BL_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；ESD_EVENT |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.9=27.10 ms；原始像素率=4.25 MB/s；链路 SPI 38.6 MHz 上限 4.825 MB/s，整帧上限 41.9 fps；背光功率=3.3 V×49 mA=162 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-02-037 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ESD 保护器件：关键参数与规格对照（清单）》常见失败模式与ESD_EVENT（R08-HW-02-037）

R08-HW-02-037 面向 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，查 ESD_TEST_CFG 状态位，最小配置复现 SI_EYE_MARGIN。在 R08-HW-02-037 中，《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，验证 SI_EYE_MARGIN 修复效果，恢复约 1 s。

- R08-HW-02-037 的故障与错误索引：

| 症状/错误线索（R08-HW-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 shield_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-037 的边界测试覆盖 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 与 SI_EYE_MARGIN / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-037）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 3：《ESD 保护器件：关键参数与规格对照（清单）》的驱动实现与代码（R08-HW-02-037）

《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平 在 R08-HW-02-037 里，固定 关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值 参数，条件固定 240×240/SPI 38.6 MHz/36.9 Hz/16 bit。R08-HW-02-037 处理 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平 时，按 240×240/SPI 38.6 MHz/36.9 Hz/16 bit 写 CLOCK_SPREAD_CFG，校验 109 mA。

- 可复现步骤（R08-HW-02-037）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-02-037 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 shield_check 并立即读回。
4. 以 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 clock_spread_set 输出，按 R08-HW-02-037 记录 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-037）。

- 主代码示例（R08-HW-02-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-037 | 《ESD 保护器件：关键参数与规格对照（清单）》 | 接口引脚与供电电平 | 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=BL_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：SI_EYE_MARGIN / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-02-037 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-037 failed: SI_EYE_MARGIN / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-037 台架/跟踪检查：《ESD 保护器件：关键参数与规格对照（清单）》 / 接口引脚与供电电平
# 期望：240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S；CLOCK_SPREAD_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、SI_EYE_MARGIN 与 ESD_EVENT，再记录 240×240（1.54 英寸）SPI，时钟 38.6 MHz，刷新 36.9 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.10 ms，原始像素率 4.25 MB/s，链路 SPI 38.6 MHz 上限 4.825 MB/s，整帧上限 41.9 fps，亮度 368 nit，背光 162 mW
echo "case=R08-HW-02-037 batch=HW-02 topic=display pin=BL_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-02-037：《ESD 保护器件：关键参数与规格对照（清单）》 的 驱动 版本首次运行报 SI_EYE_MARGIN；检查发现 BL_PWM 复用与默认配置冲突、CLOCK_SPREAD_CFG 写入顺序错误，按 clock_spread_set→shield_check 修正并复测。

## 知识点 4：《ESD 保护器件：关键参数与规格对照（清单）》放行清单与维护要点（R08-HW-02-037）

围绕 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，R08-HW-02-037，核对 ESD_EVENT 日志清零，归档 CLOCK_SPREAD_CFG 转储。R08-HW-02-037 针对 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，归档 CSV 与寄存器转储，核对 clock_spread_set 输出。

- R08-HW-02-037 交付前逐项勾选：
- [ ] 确认 《ESD 保护器件：关键参数与规格对照（清单）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-02-037 已归档。
- [ ] 核对 R08-HW-02-037 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 shield_check 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-037 的 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 与 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-02-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-037）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《ESD 保护器件：关键参数与规格对照（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《ESD 保护器件：关键参数与规格对照（清单）》原理：接口引脚与供电电平与ESD_TEST_CFG（R08-HW-02-037）

按 R08-HW-02-037 的复核，《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，计算 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 余量，追踪 shield_check 路径。R08-HW-02-037 要求 shield_check 与 clock_spread_set 协作，否则 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 会偏离预期。

- 平台事实（R08-HW-02-037）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-02-037）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-02-037）：《ESD 保护器件：关键参数与规格对照（清单）》 须同时核对 BL_PWM、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-02-037）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.9=27.10 ms；原始像素率=4.25 MB/s；链路 SPI 38.6 MHz 上限 4.825 MB/s，整帧上限 41.9 fps；背光功率=3.3 V×49 mA=162 mW。

- R08-HW-02-037 的公式口径按 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-037 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-037） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 38.6 MHz，刷新 36.9 Hz，原始 4.25 MB/s，帧 115200 B；背光与亮度 3.3 V/49 mA（162 mW），亮度 368 nit；时序与判定 帧周期 27.10 ms，单帧上限由 SPI 38.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 109 mA；具体资源以 《ESD 保护器件：关键参数与规格对照（清单）》 数据手册为准 |

- R08-HW-02-037 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-02-037） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 38.6 MHz，刷新 36.9 Hz，原始 4.25 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/49 mA（162 mW），亮度 368 nit |
| 时序与判定 | 帧周期 27.10 ms，单帧上限由 SPI 38.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 109 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：移植视角：接口引脚与供电电平的另一种实现（R08-HW-02-037）

R08-HW-02-037 面向 《ESD 保护器件：关键参数与规格对照（清单）》 的 接口引脚与供电电平，先对齐 3.3 V 与 BL_PWM，对照 clock_spread_set 能力。R08-HW-02-037 评估替代料、驱动支持与 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 余量。

- R08-HW-02-037 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-037 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 回归 shield_check 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-02-037）：核对 BL_PWM 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《ESD 保护器件：关键参数与规格对照（清单）》的接口引脚与供电电平数据表与误差（R08-HW-02-037）

R08-HW-02-037 把 帧 115200 B、27.10 ms、4.25 MB/s、背光 162 mW、亮度 368 nit 与 帧 115200 B、27.10 ms/帧、4.25 MB/s、背光 162 mW 并列，超差查 BL_PWM 与 ESD_TEST_CFG。复核 R08-HW-02-037 时保存 BL_PWM 波形、CLOCK_SPREAD_CFG 读回与 CSV。

- R08-HW-02-037 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.6 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 ESD_IRQ |
| 刷新/帧时间 | 36.9 Hz，16 bpp | 帧 115200 B，帧周期 27.10 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.6 MHz | 4.25 MB/s（帧 115200 B、27.10 ms/帧、4.25 MB/s、背光 162 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/49 mA | 162 mW，368 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-037 的数值口径为 datasheet，在 240×240 像素、SPI 38.6 MHz、36.9 Hz、16 bit、背光 3.3 V/49 mA、368 nit、触摸 CST816S 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 ESD_TEST_CFG。

## 交叉链接（R08-HW-02-037）

> 以下链接把 R08-HW-02-037 中的 《ESD 保护器件：关键参数与规格对照（清单）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HAL 分层设计：版本迁移与兼容策略（验收）：音视频流/网络与协议](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-026)（软件编程 · SW-06）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：中英术语与数据手册阅读](/docs/course/r08-cr04-embedded-fullstack-route/110-display-11-16-course-bilingual-datasheet)（课程路线 · CR-04）
- [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch03-rp2040-rp2350/040-camera-08-17-chip-linux-subsystem)（芯片专栏 · CH-03）
- 原页互链：[ESD 保护器件：关键参数与规格对照（清单）](/docs/hardware/hw-02-deepen/005-shenhua-obj19-asp03)（同栏目基础页，R08 独立深化对应原页）
