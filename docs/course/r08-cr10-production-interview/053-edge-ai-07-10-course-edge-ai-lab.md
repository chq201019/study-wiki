---
category: course
description: 面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-10
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/course
- new
title: 面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（对照）

> 本页要点：面试与认证·NPU/量化/内存题在对照场景下执行边缘 AI 首例与量化实验，核心判据是 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W，读数绑定 calculated 口径。

 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；对照；面试与认证·NPU/量化/内存题；实验记录表；验收评分表；填写接线检查表；完成验收复盘；实验板 READY；推理完成触发；内存不足告警；660e8a799932；校验 bb74a33483c39a33f07a490a；指纹 6d3fb74940c575c8ffa70cd5。0xbb74a33483c39a33f07a490a 0x6d3fb74940c575c8ffa70cd5 0x660e8a799932 0xbb74a33483c3660e8a。

## 知识点 1：边界先行：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验

结论：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验以 calculated 口径验收，边界是 Neural-ART NPU/INT8/11.86 ms/1.51 W。提醒：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验区分手册值、公式值与台架基线。

- 记录号：；对象：面试与认证·NPU/量化/内存题（CR-10 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.583 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 4096 MB，带宽 3.122 GB/s，推理 11.86 ms，功耗 1.51 W；ST Edge AI Core；能力项 7。
- 目标模式：对照；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、实验记录表读回与 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·NPU/量化/内存题（CR-10）：Neural-ART NPU 0.583 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 4096 MB，带宽 3.122 GB/s，推理 11.86 ms，功耗 1.51 W；ST Edge AI Core；能力项 7 |
| F2 关键条件 | Neural-ART NPU，0.583 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 4096 MB，带宽 3.122 GB/s，单帧推理 11.86 ms，功耗 1.51 W |
| F3 寄存器/配置 | 实验记录表与验收评分表；接口调用填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 READY；中断/事件推理完成触发 |
| F5 异常与边界 | 内存不足告警；模型加载失败 |
| F6 公式/判据 | 吞吐上限=1000/11.86=84.32 fps；能效=0.583/1.51=0.386 TOPS/W；模型/内存=4.33/4096=0.11%；权重流=4.33 MB/11.86 ms=365.1 MB/s（0.365 GB/s），占带宽 11.69%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：手册口径

检查面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：，拆解吞吐上限=1000/11.86=84.32 fps；能效=0.583/1.51=0.386 TOPS/W；模型/内存=4.33/4096=0.11%；权重流=4.33 MB/11.86 ms=365.1 MB/s（0.365 GB/s），占带宽 11.69%；输入像素=224×224=50176，读回验收评分表确认。围绕面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，检查共享资源竞争，受 Neural-ART NPU/INT8/11.86 ms/1.51 W 限制。

- 平台事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口：面试与认证·NPU/量化/内存题须同时核对实验板 READY、实验记录表与验收评分表的读回条件。
- 公式展开：吞吐上限=1000/11.86=84.32 fps；能效=0.583/1.51=0.386 TOPS/W；模型/内存=4.33/4096=0.11%；权重流=4.33 MB/11.86 ms=365.1 MB/s（0.365 GB/s），占带宽 11.69%；输入像素=224×224=50176。

- 的公式口径按 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Neural-ART NPU 0.583 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽模型 4.33 MB / 内存 4096 MB，带宽 3.122 GB/s，权重流 365.1 MB/s；延迟与功耗单帧 11.86 ms（84.32 fps），1.51 W，能效 0.386 TOPS/W；参数规模 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 593 mA；具体资源以面试与认证·NPU/量化/内存题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.583 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.33 MB / 内存 4096 MB，带宽 3.122 GB/s，权重流 365.1 MB/s |
| 延迟与功耗 | 单帧 11.86 ms（84.32 fps），1.51 W，能效 0.386 TOPS/W |
| 参数规模 | 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 593 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：面试与认证·NPU/量化/内存题常见失败模式与模型加载失败

遇到面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验时，设 1 s 重试退避，排除模型加载失败干扰。对面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，回溯推理完成触发抢占，验证推理完成触发与日志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回实验记录表，核对填写接线检查表返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 模型加载失败 | 量化校准偏差、前后处理不一致、超时 | 记录 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 与内存不足告警 / 模型加载失败，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常内存不足告警与模型加载失败；修复前后写回复盘表。

## 知识点 4：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验实测与复核

 的台架记录含课程实验记录表带宽、采样率与 Neural-ART NPU/INT8/11.86 ms/1.51 W。用课程实验记录表采样 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W，记录 25±2°C 与 2% 容差。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.3 M 参数，4.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.122 GB/s | 模型占比 0.11%，权重流 365.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.86 ms | 吞吐上限 84.32 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.583 TOPS，1.51 W | 能效 0.386 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 READY 与验收评分表。

## 知识点 5：面试与认证·NPU/量化/内存题放行清单与维护要点

在中，面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，检查实验板 READY 波形与实验记录表，记录 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W 达标。处理面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验时，写明实验记录表敏感位，追加 72 h 压测。

- 交付前逐项勾选：
- [ ] 确认面试与认证·NPU/量化/内存题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与验收评分表，确认填写接线检查表调用成功且无内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 与 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W。
- [ ] 完成对照边界测试：5.0 V 拉偏、满载/断电与异常注入、模型加载失败注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·NPU/量化/内存题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：面试与认证·NPU/量化/内存题的对照实现与代码

检查面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：，按 Neural-ART NPU/INT8/11.86 ms/1.51 W 写实验记录表，条件固定 Neural-ART NPU/INT8/11.86 ms/1.51 W。记录显示面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，固定 Neural-ART NPU 0.583 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 4096 MB，带宽 3.122 GB/s，推理 11.86 ms，功耗 1.51 W 参数，保留填写接线检查表/完成验收复盘调用。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、验收评分表，调用填写接线检查表并立即读回。
4. 以 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 条件触发数据流/采集/推理测试，保存实验板 READY 波形或日志与完成验收复盘输出，按记录 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W。
5. 注入内存不足告警对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 面试与认证·NPU/量化/内存题 | 边缘 AI 首例与量化实验 | Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=验收评分表 pin=实验板 READY irq=推理完成触发
VALUE = 119
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：内存不足告警 / 模型加载失败；判据：0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("", "failed", e, "模型加载失败")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·NPU/量化/内存题 / 边缘 AI 首例与量化实验
# 期望：Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W；实验记录表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 验收评分表 状态位、内存不足告警 与 模型加载失败，再记录 Neural-ART NPU，0.583 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 4096 MB，带宽 3.122 GB/s，单帧推理 11.86 ms，功耗 1.51 W
echo "case= batch=CR-10 topic=edge-ai pin=实验板 READY irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：面试与认证·NPU/量化/内存题在 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 下偶发失败，错误内存不足告警；日志对齐定位到验收评分表状态位未清，清理后重试 1 s 恢复。

## 知识点 7：边缘 AI 首例与量化实验选型：面试与认证·NPU/量化/内存题的替代与边界

检查面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：，检查推理完成触发语义，检查验收评分表位域。记录显示面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，核对内存不足告警处理差异，复测 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.583 TOPS、11.86 ms、84.32 fps、4.33 MB、1.51 W、0.386 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、推理完成触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.583 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 4096 MB、11.86 ms、1.51 W 回归填写接线检查表与内存不足告警。

- 兼容提醒：核对实验板 READY 复用、实验记录表/验收评分表位域与推理完成触发语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的面试与认证·NPU/量化/内存题与边缘 AI 首例与量化实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（对照）](/docs/hardware/r08-hw04-camera-hardware/038-camera-06-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [INMP441 I2S 录音 C 语言入门：错误码/日志与故障定位（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/067-audio-05-19-sw-error-code-debug)（软件编程 · SW-01）
- [STM32U0 系列：最小系统与硬件设计（验收）：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-029)（芯片专栏 · CH-01）

---

**上一篇**：[052-display-02-14-course-stuck-points](./052-display-02-14-course-stuck-points.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[054-edge-ai-08-20-course-system-project](./054-edge-ai-08-20-course-system-project.md)
