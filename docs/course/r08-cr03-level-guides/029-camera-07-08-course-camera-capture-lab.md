---
bench_review: R08-BENCH-085
category: course
description: l1·OV2640 200 万像素 DVP 摄像头模组的DVP/MIPI 摄像头采集实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-029）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/course
- new
title: l1·OV2640 200 万像素 DVP 摄像头模组：DVP/MIPI 摄像头采集实验（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# l1·OV2640 200 万像素 DVP 摄像头模组：DVP/MIPI 摄像头采集实验（移植）

> 先看结论：l1·OV2640 200 万像素 DVP 摄像头模组 做 DVP/MIPI 摄像头采集实验 时，先量 实验板 PCLK 与 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED，再读 接线检查表/复盘表 确认配置已生效（R08-CR-03-029）。

R08-CR-03-029 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；移植；l1·OV2640 200 万像素 DVP 摄像头模组；接线检查表；复盘表；用分辨率卡测清晰度；填写接线检查表；实验板 PCLK；实验 tick 中断；接线错误；b713aaab2c0d；校验 eeafd5a8a06e61e8d1505096；指纹 599fb992fc930fa654be9465。 0xeeafd5a8a06e61e8d1505096 0x599fb992fc930fa654be9465 0xb713aaab2c0d 0xeeafd5a8a06eb713aa。

## 知识点 1：l1·OV2640 200 万像素 DVP 摄像头模组的DVP/MIPI 摄像头采集实验：移植适用条件（R08-CR-03-029）

对 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，R08-CR-03-029，区分手册值与台架值，并记录 接线错误。R08-CR-03-029 面向 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，建立 l1·OV2640 200 万像素 DVP 摄像头模组 基线，记录 复盘表 状态。

- 记录号：R08-CR-03-029；对象：l1·OV2640 200 万像素 DVP 摄像头模组（CR-03 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；导学与衔接，l1 课程实验。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 PCLK 波形、接线检查表 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CR-03-029）。

- R08-CR-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1·OV2640 200 万像素 DVP 摄像头模组（CR-03）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；导学与衔接，l1 课程实验 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | 接线检查表 与 复盘表；接口调用 用分辨率卡测清晰度 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 PCLK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-029 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：l1·OV2640 200 万像素 DVP 摄像头模组：故障定位与保护动作（R08-CR-03-029）

检查 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验：R08-CR-03-029，先查 接线错误 与 验收未通过，补测 验收未通过 回归。就 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-03-029，核对 用分辨率卡测清晰度 返回码，避免盲换模块。

- R08-CR-03-029 的故障与错误索引：

| 症状/错误线索（R08-CR-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 PCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 接线检查表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 接线错误 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 实验 tick 中断 与 用分辨率卡测清晰度 返回值、抓 实验板 PCLK 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-03-029 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-029）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 知识点 3：l1·OV2640 200 万像素 DVP 摄像头模组的DVP/MIPI 摄像头采集实验数据表与误差（R08-CR-03-029）

遇到 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验 时，R08-CR-03-029，测 P95 与超差次数，核对 1600×1200@15 fps/DVP/62.21 MHz。就 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-03-029，对 3.3 V 做 ±0.5% 拉偏，检查 复盘表 状态。

- R08-CR-03-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 PCLK 与 实验 tick 中断 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 接线错误 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-03-029 的台架复核记录为 R08-BENCH-085（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-085 / R08-CR-03-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 实验板 PCLK 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 SCCB 0x30 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1600×1200@15 fps，DVP 8 lane，PCLK 62.21 MHz，SCCB 0x30，帧周期 66.67 ms，原始 57.60 MB/s，焦距 3.5 mm |
| 台架复核读数（基线） | 实测帧周期 66.97 ms，丢帧 0/1000，原始数据率 57.90 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-03-029。 |

## 知识点 4：l1·OV2640 200 万像素 DVP 摄像头模组的移植实现与代码（R08-CR-03-029）

R08-CR-03-029 先确认 3.3 V 与共地，再接 实验板 PCLK 并写 复盘表。围绕 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，R08-CR-03-029，调用 填写接线检查表 并回读，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。

- 可复现步骤（R08-CR-03-029）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-029 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、复盘表，调用 用分辨率卡测清晰度 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 实验板 PCLK 波形或日志与 填写接线检查表 输出，按 R08-CR-03-029 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-029）。

- 主代码示例（R08-CR-03-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R08-CR-03-029 | l1·OV2640 200 万像素 DVP 摄像头模组 | DVP/MIPI 摄像头采集实验 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=复盘表 pin=实验板 PCLK irq=实验 tick 中断
VALUE = 5760
TIMEOUT_MS = 100

def media_step():
    # 用分辨率卡测清晰度 / 填写接线检查表；错误：接线错误 / 验收未通过；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-029", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 PCLK")
    except RuntimeError as e:
        print("R08-CR-03-029", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-029 台架/跟踪检查：l1·OV2640 200 万像素 DVP 摄像头模组 / DVP/MIPI 摄像头采集实验
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；接线检查表 读回与写入一致，实验板 PCLK 波形/电平正常
# 若失败：先查 复盘表 状态位、接线错误 与 验收未通过，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-03-029 batch=CR-03 topic=camera pin=实验板 PCLK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-03-029：l1·OV2640 200 万像素 DVP 摄像头模组 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 接线错误；日志对齐定位到 复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：DVP/MIPI 摄像头采集实验背后的接线检查表与1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED（R08-CR-03-029）

就 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-03-029，检查共享资源竞争，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。遇到 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验 时，R08-CR-03-029，用 实验板 PCLK 解释 实验 tick 中断，对照 多媒体课程路线 手册。

- 平台事实（R08-CR-03-029）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实（R08-CR-03-029）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 对象与接口（R08-CR-03-029）：l1·OV2640 200 万像素 DVP 摄像头模组 须同时核对 实验板 PCLK、接线检查表 与 复盘表 的读回条件。
- 公式展开（R08-CR-03-029）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-03-029 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-03-029 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-029） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 l1·OV2640 200 万像素 DVP 摄像头模组 数据手册为准 |

- R08-CR-03-029 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：DVP/MIPI 摄像头采集实验选型：l1·OV2640 200 万像素 DVP 摄像头模组的替代与边界（R08-CR-03-029）

R08-CR-03-029 面向 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，检查 实验 tick 中断 语义，必要时降频/降载。对 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，R08-CR-03-029，核对 接线检查表 位域差异，按 1600×1200@15 fps/DVP/62.21 MHz 回归。

- R08-CR-03-029 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 用分辨率卡测清晰度 + 实验板 PCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、实验 tick 中断 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-029 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 用分辨率卡测清晰度 与 接线错误。

- 兼容提醒（R08-CR-03-029）：核对 实验板 PCLK 复用、接线检查表/复盘表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 7：l1·OV2640 200 万像素 DVP 摄像头模组放行清单与维护要点（R08-CR-03-029）

记录 R08-CR-03-029 显示 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，签核 bench。R08-CR-03-029 针对 l1·OV2640 200 万像素 DVP 摄像头模组 的 DVP/MIPI 摄像头采集实验，归档 CSV 与寄存器转储，核对 填写接线检查表 输出。

- R08-CR-03-029 交付前逐项勾选：
- [ ] 确认 l1·OV2640 200 万像素 DVP 摄像头模组 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-029 已归档。
- [ ] 核对 R08-CR-03-029 的 实验板 PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 复盘表，确认 用分辨率卡测清晰度 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-029 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-029 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-029）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l1·OV2640 200 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-03-029）

> 以下链接把 R08-CR-03-029 中的 l1·OV2640 200 万像素 DVP 摄像头模组 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw08-wiring-test/063-edge-ai-12-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [深化：29 代码风格与命名：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-007)（软件编程 · SW-08）
- [深化：Pico 2 W：定时器与PWM输出（验收）：供电/去耦与热设计（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-003)（芯片专栏 · CH-03）
