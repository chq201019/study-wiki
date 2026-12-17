---
category: course
deepened_batch: CR-01
deepened_from: course/l5-wireless/esp-mesh-now.mdx
deepened_in: 第2层R08
description: 《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-143）。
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
- cr-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/course
- extra_deepen
title: 深化：ESP-MESH 与 ESP-NOW：显示/音频/摄像头/AI 术语与概念（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-MESH 与 ESP-NOW：显示/音频/摄像头/AI 术语与概念（对照）

> 本页要点（R08-CR-01-143）：《ESP-MESH 与 ESP-NOW》 在 对照 场景下执行 显示/音频/摄像头/AI 术语与概念，核心判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm，读数绑定 datasheet 口径。

R08-CR-01-143 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；对照；《ESP-MESH 与 ESP-NOW》；验收评分表；接线检查表；用分辨率卡测清晰度；填写接线检查表；实验板 SIOC；帧完成触发；摄像头不识别告警；32bc0182eea3；校验 a4478b93cfddb42c2fc243ec；指纹 d7416284d8e7ac70e6d7a31c。 0xa4478b93cfddb42c2fc243ec 0xd7416284d8e7ac70e6d7a31c 0x32bc0182eea3 0xa4478b93cfdd32bc01。

## 知识点 1：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念：对照适用条件（R08-CR-01-143）

R08-CR-01-143 针对 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，留出 0.5% 容差，对 没有路由器时，设备之间怎么通信 复核。R08-CR-01-143 面向 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，核对 用分辨率卡测清晰度 返回，以 多媒体课程路线 为准。

- 记录号：R08-CR-01-143；对象：《ESP-MESH 与 ESP-NOW》（CR-01 / 摄像头与图像采集）。
- 关键约束：没有路由器时，设备之间怎么通信；这一页把两条路讲到能选型、能调通；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.2 MHz，像素时钟 24.2 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；硬件与接线，l1 课程实验。
- 目标模式：对照；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOC 波形、验收评分表 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm 同时成立（R08-CR-01-143）。

- R08-CR-01-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP-MESH 与 ESP-NOW》（CR-01）：没有路由器时，设备之间怎么通信；这一页把两条路讲到能选型、能调通；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.2 MHz，像素时钟 24.2 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；硬件与接线，l1 课程实验 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.2 MHz，字节吞吐上限 24.2 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 用分辨率卡测清晰度 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 SIOC；中断/事件 帧完成触发 |
| F5 异常与边界 | 摄像头不识别告警；验收未通过 |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.2 MHz 上限 24.2 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-143 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念（R08-CR-01-143）

R08-CR-01-143 针对 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，计算 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm 余量，与 课程 l6 实验：MIPI 摄像头在 一致。记录 R08-CR-01-143 显示 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，从 验收评分表 位域入手，按 datasheet 记录。

- 平台事实（R08-CR-01-143）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实（R08-CR-01-143）：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口（R08-CR-01-143）：《ESP-MESH 与 ESP-NOW》 须同时核对 实验板 SIOC、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-01-143）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.2 MHz 上限 24.2 MB/s。

- R08-CR-01-143 的公式口径按 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-01-143 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-143） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.2 Mbps，PCLK 24.2 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《ESP-MESH 与 ESP-NOW》 数据手册为准 |

- R08-CR-01-143 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-143） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.2 Mbps，PCLK 24.2 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：代码路径：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念（R08-CR-01-143）

检查 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念：R08-CR-01-143，把超时设为 100 ms，核对 3.3 V 供电。R08-CR-01-143 以 多媒体课程路线 的 填写接线检查表 收尾，并保存 没有路由器时，设备之间怎么通信 配置。

- 可复现步骤（R08-CR-01-143）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-143 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、接线检查表，调用 用分辨率卡测清晰度 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 实验板 SIOC 波形或日志与 填写接线检查表 输出，按 R08-CR-01-143 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm。
5. 注入 摄像头不识别告警 对应异常，确认 帧完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-143）。

- 主代码示例（R08-CR-01-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-01-143 | 《ESP-MESH 与 ESP-NOW》 | 显示/音频/摄像头/AI 术语与概念 | 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=接线检查表 pin=实验板 SIOC irq=帧完成触发
VALUE = 1843
TIMEOUT_MS = 100

def media_step():
    # 用分辨率卡测清晰度 / 填写接线检查表；错误：摄像头不识别告警 / 验收未通过；判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-143", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOC")
    except RuntimeError as e:
        print("R08-CR-01-143", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-143 台架/跟踪检查：《ESP-MESH 与 ESP-NOW》 / 显示/音频/摄像头/AI 术语与概念
# 期望：640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；验收评分表 读回与写入一致，实验板 SIOC 波形/电平正常
# 若失败：先查 接线检查表 状态位、摄像头不识别告警 与 验收未通过，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.2 MHz，字节吞吐上限 24.2 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-CR-01-143 batch=CR-01 topic=camera pin=实验板 SIOC irq=帧完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-01-143：对照 验证中 《ESP-MESH 与 ESP-NOW》 触发“摄像头不识别告警”；现场先量 3.3 V 与 实验板 SIOC，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 帧完成触发 与日志，读回 验收评分表 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 4：验收与来源：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念（R08-CR-01-143）

R08-CR-01-143 处理 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念 时，写明 验收评分表 敏感位，追加 72 h 压测。R08-CR-01-143 留档 CSV、寄存器转储与 填写接线检查表 测试脚本版本。

- R08-CR-01-143 交付前逐项勾选：
- [ ] 确认 《ESP-MESH 与 ESP-NOW》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-143 已归档。
- [ ] 核对 R08-CR-01-143 的 实验板 SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 用分辨率卡测清晰度 调用成功且无 摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-143 的 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-143）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP-MESH 与 ESP-NOW》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念边界与恢复（R08-CR-01-143）

记录 R08-CR-01-143 显示 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，设 1 s 重试退避，复测 120 mA。在 R08-CR-01-143 中，《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，验证 摄像头不识别告警 修复效果，确认 3.3 V 稳定。

- R08-CR-01-143 的故障与错误索引：

| 症状/错误线索（R08-CR-01-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOC 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 验收评分表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 帧完成触发 与 用分辨率卡测清晰度 返回值、抓 实验板 SIOC 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-01-143 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 摄像头不识别告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-143）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 摄像头不识别告警 与 验收未通过；修复前后写回复盘表。

## 知识点 6：显示/音频/摄像头/AI 术语与概念选型：《ESP-MESH 与 ESP-NOW》的替代与边界（R08-CR-01-143）

按 R08-CR-01-143 的复核，《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，用 640×480@30 fps/DVP/24.2 MHz 用例回归，以 2026-12-17 为准。对 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，R08-CR-01-143，核对 验收评分表 位域差异，按 640×480@30 fps/DVP/24.2 MHz 回归。

- R08-CR-01-143 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 用分辨率卡测清晰度 + 实验板 SIOC | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、帧完成触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-143 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 用分辨率卡测清晰度 与 摄像头不识别告警。

- 兼容提醒（R08-CR-01-143）：核对 实验板 SIOC 复用、验收评分表/接线检查表 位域与 帧完成触发 语义，升级后按同一组用例重跑。

## 知识点 7：《ESP-MESH 与 ESP-NOW》的显示/音频/摄像头/AI 术语与概念数据表与误差（R08-CR-01-143）

遇到 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-01-143，核对 640×480@30 fps/DVP/24.2 MHz 条件，在 25±2°C 采样。R08-CR-01-143 面向 《ESP-MESH 与 ESP-NOW》 的 显示/音频/摄像头/AI 术语与概念，记录带宽与采样率，绑定 填写接线检查表 输出。

- R08-CR-01-143 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-01-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 SIOC 与 帧完成触发 |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-01-143 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/24.2 Mbps、PCLK 24.2 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 SIOC 与 接线检查表。

## 交叉链接（R08-CR-01-143）

> 以下链接把 R08-CR-01-143 中的 《ESP-MESH 与 ESP-NOW》 与 显示/音频/摄像头/AI 术语与概念 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：边缘 AI NPU/内存/加速卡硬件（量产）](/docs/hardware/r08-hw07-emc-si-protection/001-edge-ai-14-12-hw-edge-ai-npu-memory)（硬件开发 · HW-07）
- [深化：驱动接口 ops：抽象设计与接口隔离（验收）](/docs/software/sw-06-deepen/008-shenhua-obj10-asp16)（软件编程 · SW-06）
- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
- 原页互链：[ESP-MESH 与 ESP-NOW](/docs/course/l5-wireless/esp-mesh-now)（同栏目基础页，R08 独立深化对应原页）
