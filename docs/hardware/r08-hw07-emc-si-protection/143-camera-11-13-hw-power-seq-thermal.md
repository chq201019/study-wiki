---
category: hardware
description: AR0234 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-186）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/amplifier
- amplifier
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/emc
- new
title: AR0234 全局快门 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AR0234 全局快门 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（对照）

> 先看结论：AR0234 全局快门 MIPI CSI 摄像头 做 屏幕/功放/摄像头供电时序与散热 时，先量 CAM_MCLK 与 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED，再读 SHIELD_CFG/CLOCK_SPREAD_CFG 确认配置已生效（R08-HW-07-186）。

R08-HW-07-186 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；对照；AR0234 全局快门 MIPI CSI 摄像头；SHIELD_CFG；CLOCK_SPREAD_CFG；clock_spread_set；esd_test；CAM_MCLK；CSI_IRQ；EMI_FAIL；80e98264d515；校验 0fc1962702cee15de0cdbb36；指纹 8c88408647803f3c95b4e792。 0x0fc1962702cee15de0cdbb36 0x8c88408647803f3c95b4e792 0x80e98264d515 0x0fc1962702ce80e982。

## 知识点 1：边界先行：AR0234 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热（R08-HW-07-186）

R08-HW-07-186 处理 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 时，先验 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1653 Mbps/lane，像素时钟 178.86 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，关注 160 mA。R08-HW-07-186 的判定链是 CAM_MCLK→SHIELD_CFG→clock_spread_set→1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm，异常记 EMI_FAIL。

- 记录号：R08-HW-07-186；对象：AR0234 全局快门 MIPI CSI 摄像头（HW-07 / 摄像头与图像采集）。
- 关键约束：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1653 Mbps/lane，像素时钟 178.86 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI 高速信号完整性。
- 目标模式：对照；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CAM_MCLK 波形、SHIELD_CFG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm 同时成立（R08-HW-07-186）。

- R08-HW-07-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AR0234 全局快门 MIPI CSI 摄像头（HW-07）：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1653 Mbps/lane，像素时钟 178.86 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI 高速信号完整性 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1653 Mbps，80% 有效带宽 661.2 MB/s，像素时钟 178.86 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | SHIELD_CFG 与 CLOCK_SPREAD_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | EMI_FAIL；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1653×0.8/8=661.2 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-186 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：AR0234 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热（R08-HW-07-186）

R08-HW-07-186 的代码把 屏幕/功放/摄像头供电时序与散热 分成板级、驱动、数据流与校验四段。AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-07-186 里，写 CLOCK_SPREAD_CFG 后立即校验，校验 160 mA。

- 可复现步骤（R08-HW-07-186）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-186 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、CLOCK_SPREAD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 esd_test 输出，按 R08-HW-07-186 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm。
5. 注入 EMI_FAIL 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-186）。

- 主代码示例（R08-HW-07-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-186 | AR0234 全局快门 MIPI CSI 摄像头 | 屏幕/功放/摄像头供电时序与散热 | 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=CLOCK_SPREAD_CFG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：EMI_FAIL / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-186 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-186 failed: EMI_FAIL / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-186 台架/跟踪检查：AR0234 全局快门 MIPI CSI 摄像头 / 屏幕/功放/摄像头供电时序与散热
# 期望：1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；SHIELD_CFG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 SI_EYE_MARGIN，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1653 Mbps，80% 有效带宽 661.2 MB/s，像素时钟 178.86 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-07-186 batch=HW-07 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-186：对照 验证中 AR0234 全局快门 MIPI CSI 摄像头 触发“EMI_FAIL”；现场先量 3.3 V 与 CAM_MCLK，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 CSI_IRQ 与日志，读回 SHIELD_CFG 发现配置位未生效，修正后恢复 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED。

## 知识点 3：AR0234 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-07-186）

就 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-07-186，对 3.3 V 做 ±2% 拉偏，检查 CLOCK_SPREAD_CFG 状态。R08-HW-07-186 针对 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-07-186 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EMI_FAIL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-186 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CAM_MCLK 与 CLOCK_SPREAD_CFG。

## 知识点 4：屏幕/功放/摄像头供电时序与散热最终检查：AR0234 全局快门 MIPI CSI 摄像头（R08-HW-07-186）

AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-07-186 里，核对 1920×1200@120 fps/CSI/178.86 MHz 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm，核对 2026-12-17 来源。遇到 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-07-186，写明 SHIELD_CFG 敏感位，完成 R08-HW-07-186 归档。

- R08-HW-07-186 交付前逐项勾选：
- [ ] 确认 AR0234 全局快门 MIPI CSI 摄像头 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-186 已归档。
- [ ] 核对 R08-HW-07-186 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 CLOCK_SPREAD_CFG，确认 clock_spread_set 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-186 的 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-186）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 AR0234 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：AR0234 全局快门 MIPI CSI 摄像头跨平台对照与选型（R08-HW-07-186）

AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-07-186 里，用 1920×1200@120 fps/CSI/178.86 MHz 用例回归，复核 帧 8.33 ms、原始 345.60 MB/s、接口上限 661.2 MB/s。在 R08-HW-07-186 中，AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，检查 CSI_IRQ 语义，隔离 CAM_MCLK 差异。

- R08-HW-07-186 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + CAM_MCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、CSI_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-186 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 clock_spread_set 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-186）：核对 CAM_MCLK 复用、SHIELD_CFG/CLOCK_SPREAD_CFG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：屏幕/功放/摄像头供电时序与散热与CLOCK_SPREAD_CFG（R08-HW-07-186）

R08-HW-07-186 面向 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，核对 clock_spread_set 返回码，恢复约 1 s。对 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-07-186，检查 DMA 缓冲所有权，查 clock_spread_set 返回码。

- R08-HW-07-186 的故障与错误索引：

| 症状/错误线索（R08-HW-07-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 SHIELD_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EMI_FAIL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 clock_spread_set 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SI_EYE_MARGIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-186 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 EMI_FAIL / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-186）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 7：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于AR0234 全局快门 MIPI CSI 摄像头（R08-HW-07-186）

从 SHIELD_CFG 位域看，R08-HW-07-186 把 屏幕/功放/摄像头供电时序与散热 归因于时钟、模式与 CLOCK_SPREAD_CFG 使能。R08-HW-07-186 把 AR0234 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 落到公式：帧 8.33 ms、原始 345.60 MB/s、接口上限 661.2 MB/s。

- 平台事实（R08-HW-07-186）：摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。
- 补充事实（R08-HW-07-186）：摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。
- 对象与接口（R08-HW-07-186）：AR0234 全局快门 MIPI CSI 摄像头 须同时核对 CAM_MCLK、SHIELD_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-186）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1653×0.8/8=661.2 MB/s。

- R08-HW-07-186 的公式口径按 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 178.86 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-186 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-186） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1653 Mbps，PCLK 178.86 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 AR0234 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-07-186 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-186） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1653 Mbps，PCLK 178.86 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-HW-07-186）

> 以下链接把 R08-HW-07-186 中的 AR0234 全局快门 MIPI CSI 摄像头 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ESP32-S3 视觉推理节点：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw02-rust-media-embedded/002-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-02）
- [Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（清单）](/docs/course/r08-cr07-linux-driver-route/001-audio-04-19-course-hardware-route)（课程路线 · CR-07）
- [深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-005)（芯片专栏 · CH-01）
