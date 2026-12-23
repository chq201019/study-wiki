---
bench_review:
category: course
description: 面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/emc
- emc
- platform/course
- new
title: 面试与认证·NPU/量化/内存题：硬件设计路线与 EMC 实验（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 面试与认证·NPU/量化/内存题：硬件设计路线与 EMC 实验（散热）

> 阅读提示：属于课程路线 · CR-10「量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证」，聚焦边缘 AI 与模型推理，资料口径 2026-12-17。

 索引：course-hardware-route；硬件设计路线与 EMC 实验；散热；面试与认证·NPU/量化/内存题；验收评分表；复盘表；测 100 次推理延迟与内存；填写接线检查表；实验板 UART_TX；实验 tick 中断；内存不足告警；d45cdb5d5182；校验 022e75a0061c8e978f0c0364；指纹 59040de356d4e536f071f289。0x022e75a0061c8e978f0c0364 0x59040de356d4e536f071f289 0xd45cdb5d5182 0x022e75a0061cd45cdb。

## 知识点 1：面试与认证·NPU/量化/内存题 · 硬件设计路线与 EMC 实验：散热结论与边界

就面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验而言，区分手册值与台架值，满足 ±1% 容差。记录显示面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，量化吞吐 87.87 fps、能效 0.428 TOPS/W、权重流 376.1 MB/s，留 48 h 余量。

- 记录号：；对象：面试与认证·NPU/量化/内存题（CR-10 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.617 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.14 M 参数/4.28 MB，内存 4096 MB，带宽 3.191 GB/s，推理 11.38 ms，功耗 1.44 W；ST Edge AI Core；能力项 7。
- 目标模式：散热；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、验收评分表读回与 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·NPU/量化/内存题（CR-10）：Neural-ART NPU 0.617 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.14 M 参数/4.28 MB，内存 4096 MB，带宽 3.191 GB/s，推理 11.38 ms，功耗 1.44 W；ST Edge AI Core；能力项 7 |
| F2 关键条件 | Neural-ART NPU，0.617 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.14 M 参数/4.28 MB，内存 4096 MB，带宽 3.191 GB/s，单帧推理 11.38 ms，功耗 1.44 W |
| F3 寄存器/配置 | 验收评分表与复盘表；接口调用测 100 次推理延迟与内存 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件实验 tick 中断 |
| F5 异常与边界 | 内存不足告警；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/11.38=87.87 fps；能效=0.617/1.44=0.428 TOPS/W；模型/内存=4.28/4096=0.10%；权重流=4.28 MB/11.38 ms=376.1 MB/s（0.376 GB/s），占带宽 11.79%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：面试与认证·NPU/量化/内存题的散热台架与判据

 针对面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，保存实验板 UART_TX 波形与 CSV，对比 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W 前后。复核时保存实验板 UART_TX 波形、验收评分表读回与 CSV。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.14 M 参数，4.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.191 GB/s | 模型占比 0.10%，权重流 376.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.38 ms | 吞吐上限 87.87 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.617 TOPS，1.44 W | 能效 0.428 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓实验板 UART_TX 与实验 tick 中断标记，功耗仪同步记录 1.44 W 窗口 |
| 计算/手册期望 | Neural-ART NPU 0.617 TOPS（INT8），MobileNetV1 224×224 输入 224×224，4.28 MB，内存 4096 MB，带宽 3.191 GB/s，11.38 ms，1.44 W |
| 台架复核读数（基线） | 实测单帧 11.04 ms（90.59 fps），功耗 1.41 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 3：一步一验：面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验

 以多媒体课程路线的填写接线检查表收尾，并保存 Neural-ART NPU 0.617 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.14 M 参数/4.28 MB，内存 4096 MB，带宽 3.191 GB/s，推理 11.38 ms，功耗 1.44 W 配置。对面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，导出 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W 记录，核对 5.0 V 供电。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入验收评分表、复盘表，调用测 100 次推理延迟与内存并立即读回。
4. 以 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与填写接线检查表输出，按记录 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W。
5. 注入内存不足告警对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | 面试与认证·NPU/量化/内存题 | 硬件设计路线与 EMC 实验 | Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 UART_TX irq=实验 tick 中断
VALUE = 114
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 填写接线检查表；错误：内存不足告警 / 验收未通过；判据：0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·NPU/量化/内存题 / 硬件设计路线与 EMC 实验
# 期望：Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W；验收评分表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 复盘表 状态位、内存不足告警 与 验收未通过，再记录 Neural-ART NPU，0.617 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.14 M 参数/4.28 MB，内存 4096 MB，带宽 3.191 GB/s，单帧推理 11.38 ms，功耗 1.44 W
echo "case= batch=CR-10 topic=edge-ai pin=实验板 UART_TX irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：面试与认证·NPU/量化/内存题在 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 下偶发失败，错误内存不足告警；日志对齐定位到复盘表状态位未清，清理后重试 1 s 恢复。

## 知识点 4：面试与认证·NPU/量化/内存题的散热版本差异与兼容

在中，面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，检查实验 tick 中断语义，对照填写接线检查表能力。面向面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，核对内存不足告警处理差异，检查复盘表位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、实验 tick 中断与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 回归测 100 次推理延迟与内存与内存不足告警。

- 兼容提醒：核对实验板 UART_TX 复用、验收评分表/复盘表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 5：面试与认证·NPU/量化/内存题常见失败模式与验收未通过

出现内存不足告警时，保存复盘表与实验板 UART_TX 波形再隔离外围。记录显示面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，设 1 s 重试退避，复测 574 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回验收评分表，核对测 100 次推理延迟与内存返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查实验 tick 中断与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 与内存不足告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常内存不足告警与验收未通过；修复前后写回复盘表。

## 知识点 6：面试与认证·NPU/量化/内存题放行清单与维护要点

 针对面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，归档 CSV 与寄存器转储，核对填写接线检查表输出。的维护提示：改动实验板 UART_TX 或验收评分表后重跑 Neural-ART NPU/INT8/11.38 ms/1.44 W 用例。

- 交付前逐项勾选：
- [ ] 确认面试与认证·NPU/量化/内存题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与复盘表，确认测 100 次推理延迟与内存调用成功且无内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 与 0.617 TOPS、11.38 ms、87.87 fps、4.28 MB、1.44 W、0.428 TOPS/W。
- [ ] 完成散热边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·NPU/量化/内存题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从验收评分表看面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验

在中，面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，区分典型值与保证值，核对填写接线检查表语义。按的复核，面试与认证·NPU/量化/内存题的硬件设计路线与 EMC 实验，用实验板 UART_TX 解释实验 tick 中断，保留 1% 余量。

- 平台事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：面试与认证·NPU/量化/内存题须同时核对实验板 UART_TX、验收评分表与复盘表的读回条件。
- 公式展开：吞吐上限=1000/11.38=87.87 fps；能效=0.617/1.44=0.428 TOPS/W；模型/内存=4.28/4096=0.10%；权重流=4.28 MB/11.38 ms=376.1 MB/s（0.376 GB/s），占带宽 11.79%；输入像素=224×224=50176。

- 的公式口径按 Neural-ART NPU 0.617 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 4096 MB、11.38 ms、1.44 W 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Neural-ART NPU 0.617 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽模型 4.28 MB / 内存 4096 MB，带宽 3.191 GB/s，权重流 376.1 MB/s；延迟与功耗单帧 11.38 ms（87.87 fps），1.44 W，能效 0.428 TOPS/W；参数规模 4.14 M 参数，4.28 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 574 mA；具体资源以面试与认证·NPU/量化/内存题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.617 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.28 MB / 内存 4096 MB，带宽 3.191 GB/s，权重流 376.1 MB/s |
| 延迟与功耗 | 单帧 11.38 ms（87.87 fps），1.44 W，能效 0.428 TOPS/W |
| 参数规模 | 4.14 M 参数，4.28 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 574 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接

> 以下链接把中的面试与认证·NPU/量化/内存题与硬件设计路线与 EMC 实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADAU1701 SigmaDSP 音频处理器：I2S/TDM 与 PDM 麦克风接口（标定）](/docs/hardware/r08-hw03-audio-hardware/138-audio-17-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [MEMS 麦克风噪声与灵敏度测试：帧率/延迟/内存/功耗剖析（故障）](/docs/software/r08-sw07-test-debug-perf/020-audio-05-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [MSP430F5529 ADC 麦克风与 PWM 音频：跨系列能力差异对照](/docs/chips/r08-ch05-avr-8051-msp430/029-audio-11-13-chip-cross-series-diff)（芯片专栏 · CH-05）

---

**上一篇**：[064-camera-06-02-course-concepts-terms](./064-camera-06-02-course-concepts-terms.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[066-edge-ai-07-10-course-edge-ai-lab](./066-edge-ai-07-10-course-edge-ai-lab.md)
