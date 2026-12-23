---
category: course
description: l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/course
- new
title: l2·IMX219 800 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l2·IMX219 800 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量（低功耗）

> 核心结论：l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量必须同时核对实验板 SIOC 波形、复盘表读回与实验记录表状态，缺一不可。

 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；低功耗；l2·IMX219 800 万像素 MIPI CSI 摄像头；复盘表；实验记录表；完成验收复盘；填写接线检查表；实验板 SIOC；帧完成触发；摄像头不识别告警；3e7eba18cab7；校验 3061c3a2e938528f0ee912de；指纹 f2532f133b5a58ae1ba70f4f。0x3061c3a2e938528f0ee912de 0xf2532f133b5a58ae1ba70f4f 0x3e7eba18cab7 0x3061c3a2e9383e7eba。

## 知识点 1：l2·IMX219 800 万像素 MIPI CSI 摄像头 · 推理延迟/内存/功耗测量：低功耗结论与边界

对 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，固定 1920×1080@30 fps/CSI/73.16 MHz 边界，条件为 1920×1080@30 fps/CSI/73.16 MHz。对 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，区分手册值与台架值，并记录摄像头不识别告警。

- 记录号：；对象：l2·IMX219 800 万像素 MIPI CSI 摄像头（CR-03 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 909 Mbps/lane，像素时钟 73.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；导学与衔接，l2 课程实验。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOC 波形、复盘表读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l2·IMX219 800 万像素 MIPI CSI 摄像头（CR-03）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 909 Mbps/lane，像素时钟 73.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；导学与衔接，l2 课程实验 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×909 Mbps，80% 有效带宽 181.8 MB/s，像素时钟 73.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | 复盘表与实验记录表；接口调用完成验收复盘 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 SIOC；中断/事件帧完成触发 |
| F5 异常与边界 | 摄像头不识别告警；验收未通过 |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×909×0.8/8=181.8 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从复盘表到完成验收复盘：l2·IMX219 800 万像素 MIPI CSI 摄像头配置

l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量在里，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 909 Mbps/lane，像素时钟 73.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无参数，条件固定 1920×1080@30 fps/CSI/73.16 MHz。检查 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量：，按 1920×1080@30 fps/CSI/73.16 MHz 写复盘表，条件固定 1920×1080@30 fps/CSI/73.16 MHz。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-03 基线与 2026-12-17 资料版本。
2. 核对实验板 SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入复盘表、实验记录表，调用完成验收复盘并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无条件触发数据流/采集/推理测试，保存实验板 SIOC 波形或日志与填写接线检查表输出，按记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm。
5. 注入摄像头不识别告警对应异常，确认帧完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | l2·IMX219 800 万像素 MIPI CSI 摄像头 | 推理延迟/内存/功耗测量 | 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=实验记录表 pin=实验板 SIOC irq=帧完成触发
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 填写接线检查表；错误：摄像头不识别告警 / 验收未通过；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOC")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：l2·IMX219 800 万像素 MIPI CSI 摄像头 / 推理延迟/内存/功耗测量
# 期望：1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；复盘表 读回与写入一致，实验板 SIOC 波形/电平正常
# 若失败：先查 实验记录表 状态位、摄像头不识别告警 与 验收未通过，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×909 Mbps，80% 有效带宽 181.8 MB/s，像素时钟 73.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case= batch=CR-03 topic=camera pin=实验板 SIOC irq=帧完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量出现摄像头不识别告警，复现条件 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无；保存实验记录表状态与实验板 SIOC 波形后排除外围，确认完成验收复盘返回值被忽略，补错误检查后通过。

## 知识点 3：移植视角：推理延迟/内存/功耗测量的另一种实现

按的复核，l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，比较多媒体课程路线能力，复核帧 33.33 ms、原始 77.76 MB/s、接口上限 181.8 MB/s。围绕 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，核对复盘表位域差异，复核帧 33.33 ms、原始 77.76 MB/s、接口上限 181.8 MB/s。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 SIOC | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、帧完成触发与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无回归完成验收复盘与摄像头不识别告警。

- 兼容提醒：核对实验板 SIOC 复用、复盘表/实验记录表位域与帧完成触发语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量

围绕 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，用实验板 SIOC 解释帧完成触发，读回实验记录表确认。检查 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量：，拆解像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×909×0.8/8=181.8 MB/s，读回实验记录表确认。

- 平台事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 补充事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口：l2·IMX219 800 万像素 MIPI CSI 摄像头须同时核对实验板 SIOC、复盘表与实验记录表的读回条件。
- 公式展开：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×909×0.8/8=181.8 MB/s。

- 的公式口径按 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。|
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/909 Mbps，PCLK 73.16 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；帧缓冲预算单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 l2·IMX219 800 万像素 MIPI CSI 摄像头数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/909 Mbps，PCLK 73.16 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：l2·IMX219 800 万像素 MIPI CSI 摄像头放行清单与维护要点

对 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，附填写接线检查表测试脚本，更新回归脚本。面向 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，加入 72 h 压测，确认实验板 SIOC 无冲突。

- 交付前逐项勾选：
- [ ] 确认 l2·IMX219 800 万像素 MIPI CSI 摄像头型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回复盘表与实验记录表，确认完成验收复盘调用成功且无摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l2·IMX219 800 万像素 MIPI CSI 摄像头的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量：期望值、容差与读数

对 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，复核 150 mA 峰值，口径标 calculated。针对 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，对 3.3 V 做 ±0.5% 拉偏，口径标 calculated。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 SIOC 与帧完成触发 |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 SIOC 与实验记录表。

## 知识点 7：l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量边界与恢复

记录显示 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm，对照多媒体课程路线勘误。就 l2·IMX219 800 万像素 MIPI CSI 摄像头的推理延迟/内存/功耗测量而言，抓日志与课程实验记录表波形，复测 150 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回复盘表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查帧完成触发与完成验收复盘返回值、抓实验板 SIOC 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.8 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/909 Mbps、PCLK 73.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与摄像头不识别告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常摄像头不识别告警与验收未通过；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 l2·IMX219 800 万像素 MIPI CSI 摄像头与推理延迟/内存/功耗测量放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（硬件开发 · HW-02）
- [RK3588 NPU 推理延迟与功耗台架：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw07-test-debug-perf/076-edge-ai-10-11-sw-prepost-nms-accuracy)（软件编程 · SW-07）
- [RK3568 + ES8388 ASoC 声卡：勘误/限制与规避（对照）](/docs/chips/r08-ch07-linux-soc-media/014-audio-04-14-chip-errata-limit)（芯片专栏 · CH-07）

---

**上一篇**：[l0·OV7670 VGA DVP 摄像头模组：接口接线与电平检查实验（压测）](./008-camera-03-03-course-wiring-level-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[010-edge-ai-28-17-course-study-plan-review](./010-edge-ai-28-17-course-study-plan-review.md)
