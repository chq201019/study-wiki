---
category: course
description: 嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/quantization
- quantization
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·MIPI CSI 与 ISP：Linux/RTOS 综合项目实验（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·MIPI CSI 与 ISP：Linux/RTOS 综合项目实验（量化）

> 核心结论：嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验必须同时核对实验板 SIOC 波形、接线检查表读回与实验记录表状态，缺一不可。

 索引：course-system-project；Linux/RTOS 综合项目实验；量化；嵌入式全栈路线·MIPI CSI 与 ISP；接线检查表；实验记录表；填写接线检查表；读取传感器 ID 并输出一帧；实验板 SIOC；VSYNC 下降沿触发；摄像头不识别告警；ad8ff3d05ebc；校验 2abd18298e195005e0e12d1f；指纹 c341719901c94053f6fc6ee3。0x2abd18298e195005e0e12d1f 0xc341719901c94053f6fc6ee3 0xad8ff3d05ebc 0x2abd18298e19ad8ff3。

## 知识点 1：边界先行：嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验

 针对嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，建立嵌入式全栈路线·MIPI CSI 与 ISP 基线，按 calculated 留痕。对嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，检查摄像头不识别告警边界，再查 VSYNC 下降沿触发计数。

- 记录号：；对象：嵌入式全栈路线·MIPI CSI 与 ISP（CR-04 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 76.37 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；阶段 6。
- 目标模式：量化；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOC 波形、接线检查表读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·MIPI CSI 与 ISP（CR-04）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 76.37 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；阶段 6 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 76.37 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | 接线检查表与实验记录表；接口调用填写接线检查表 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 SIOC；中断/事件 VSYNC 下降沿触发 |
| F5 异常与边界 | 摄像头不识别告警；接线错误 |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验

 处理嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验时，保留板级适配层，评估摄像头不识别告警差异。面向嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 SIOC | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、VSYNC 下降沿触发与读取传感器 ID 并输出一帧语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无回归填写接线检查表与摄像头不识别告警。

- 兼容提醒：核对实验板 SIOC 复用、接线检查表/实验记录表位域与 VSYNC 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：Linux/RTOS 综合项目实验与实验记录表

若接线错误偶发，抓日志与课程实验记录表波形做时间对齐。就嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验而言，抓日志与课程实验记录表波形，复测 150 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回接线检查表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VSYNC 下降沿触发与填写接线检查表返回值、抓实验板 SIOC 波形 | 修正地址/上拉/设备树 |
| 接线错误 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与摄像头不识别告警 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常摄像头不识别告警与接线错误；修复前后写回复盘表。

## 知识点 4：从接线检查表看嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验

按的复核，嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，用实验板 SIOC 解释 VSYNC 下降沿触发，保留 5% 余量。在中，嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，按帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s 估算，追踪填写接线检查表路径。

- 平台事实：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口：嵌入式全栈路线·MIPI CSI 与 ISP 须同时核对实验板 SIOC、接线检查表与实验记录表的读回条件。
- 公式展开：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s。

- 的公式口径按 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。|
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/911 Mbps，PCLK 76.37 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光无；帧缓冲预算单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以嵌入式全栈路线·MIPI CSI 与 ISP 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/911 Mbps，PCLK 76.37 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验实测与复核

检查嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验：，连续记录 100 次，在 25±2°C 采样。用课程实验记录表采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm，记录 25±2°C 与 5% 容差。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 SIOC 与 VSYNC 下降沿触发 |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 SIOC 与实验记录表。

## 知识点 6：可复现步骤：嵌入式全栈路线·MIPI CSI 与 ISP的Linux/RTOS 综合项目实验

 处理嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验时，检查 3.3 V 与极性，条件固定 1920×1080@30 fps/CSI/76.37 MHz。对嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 76.37 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光无参数，失败进摄像头不识别告警分支。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、实验记录表，调用填写接线检查表并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无条件触发数据流/采集/推理测试，保存实验板 SIOC 波形或日志与读取传感器 ID 并输出一帧输出，按记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm。
5. 注入摄像头不识别告警对应异常，确认 VSYNC 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·MIPI CSI 与 ISP | Linux/RTOS 综合项目实验 | 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=实验记录表 pin=实验板 SIOC irq=VSYNC 下降沿触发
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 读取传感器 ID 并输出一帧；错误：摄像头不识别告警 / 接线错误；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOC")
    except RuntimeError as e:
        print("", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·MIPI CSI 与 ISP / Linux/RTOS 综合项目实验
# 期望：1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；接线检查表 读回与写入一致，实验板 SIOC 波形/电平正常
# 若失败：先查 实验记录表 状态位、摄像头不识别告警 与 接线错误，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 76.37 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case= batch=CR-04 topic=camera pin=实验板 SIOC irq=VSYNC 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场：嵌入式全栈路线·MIPI CSI 与 ISP 的量化版本首次运行报摄像头不识别告警；检查发现实验板 SIOC 复用与默认配置冲突、接线检查表写入顺序错误，按读取传感器 ID 并输出一帧→填写接线检查表修正并复测。

## 知识点 7：嵌入式全栈路线·MIPI CSI 与 ISP的量化证据链与复盘

检查嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验：，确认 100 次冷启动，移交课程实验记录表配置。遇到嵌入式全栈路线·MIPI CSI 与 ISP 的 Linux/RTOS 综合项目实验时，核对 1920×1080@30 fps/CSI/76.37 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm，缺证据不放行。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·MIPI CSI 与 ISP 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与实验记录表，确认填写接线检查表调用成功且无摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.37 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光无与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm。
- [ ] 完成量化边界测试：3.3 V 拉偏、满载/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·MIPI CSI 与 ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·MIPI CSI 与 ISP 与 Linux/RTOS 综合项目实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Mega 2560：时钟复位与启动配置：高速信号完整性与 EMC/ESD 保护](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-005)（硬件开发 · HW-01）
- [C++ 智能指针：函数接口与模块化（复盘）：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-019)（软件编程 · SW-01）
- [MSP430F5529 + SSD1306 SPI OLED：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/020-display-09-08-chip-pinmux-conflict)（芯片专栏 · CH-05）

---

**上一篇**：[嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](./042-camera-07-17-course-study-plan-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[044-edge-ai-10-08-course-camera-capture-lab](./044-edge-ai-10-08-course-camera-capture-lab.md)
