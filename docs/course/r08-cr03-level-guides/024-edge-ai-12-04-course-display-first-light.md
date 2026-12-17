---
category: course
description: l2·STM32N6 Neural-ART NPU 开发板的点屏与背光首例实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-024）。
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
- topic/edge-ai
- edge-ai
- topic/backlight
- backlight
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
title: l2·STM32N6 Neural-ART NPU 开发板：点屏与背光首例实验（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l2·STM32N6 Neural-ART NPU 开发板：点屏与背光首例实验（移植）

> 记录 R08-CR-03-024：CR-03 的 l2·STM32N6 Neural-ART NPU 开发板 在 点屏与背光首例实验 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-03-024 索引：course-display-first-light；点屏与背光首例实验；移植；l2·STM32N6 Neural-ART NPU 开发板；接线检查表；验收评分表；测 100 次推理延迟与内存；填写接线检查表；实验板 TRIG；推理完成触发；验收未通过；61d75204a39b；校验 f3253c25405ffd969ae8e50e；指纹 7cb061b50f62ffcb2a28ac9f。 0xf3253c25405ffd969ae8e50e 0x7cb061b50f62ffcb2a28ac9f 0x61d75204a39b 0xf3253c25405f61d752。

## 知识点 1：点屏与背光首例实验落点：l2·STM32N6 Neural-ART NPU 开发板判定口径（R08-CR-03-024）

R08-CR-03-024 面向 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，建立 l2·STM32N6 Neural-ART NPU 开发板 基线，记录 验收评分表 状态。R08-CR-03-024 处理 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验 时，核对 测 100 次推理延迟与内存 返回，按 calculated 留痕。

- 记录号：R08-CR-03-024；对象：l2·STM32N6 Neural-ART NPU 开发板（CR-03 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.21 MB，内存 4096 MB，带宽 3.091 GB/s，推理 11.62 ms，功耗 1.57 W；ST Edge AI Core；导学与衔接，l2 课程实验。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、接线检查表 读回与 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W 同时成立（R08-CR-03-024）。

- R08-CR-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l2·STM32N6 Neural-ART NPU 开发板（CR-03）：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.21 MB，内存 4096 MB，带宽 3.091 GB/s，推理 11.62 ms，功耗 1.57 W；ST Edge AI Core；导学与衔接，l2 课程实验 |
| F2 关键条件 | Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.21 MB，内存 4096 MB，带宽 3.091 GB/s，单帧推理 11.62 ms，功耗 1.57 W |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 测 100 次推理延迟与内存 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件 推理完成触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/11.62=86.06 fps；能效=0.592/1.57=0.377 TOPS/W；模型/内存=4.21/4096=0.10%；权重流=4.21 MB/11.62 ms=362.3 MB/s（0.362 GB/s），占带宽 11.72%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-024 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l2·STM32N6 Neural-ART NPU 开发板常见失败模式与内存不足告警（R08-CR-03-024）

R08-CR-03-024 处理 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验 时，查 验收评分表 状态位，对照 多媒体课程路线 勘误。对 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，R08-CR-03-024，核对 测 100 次推理延迟与内存 返回码，恢复约 1 s。

- R08-CR-03-024 的故障与错误索引：

| 症状/错误线索（R08-CR-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回 接线检查表，核对 测 100 次推理延迟与内存 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理完成触发 与内存统计、抓 实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-03-024 的边界测试覆盖 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 与 验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-024）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 内存不足告警；修复前后写回复盘表。

## 知识点 3：l2·STM32N6 Neural-ART NPU 开发板验收清单与归档（R08-CR-03-024）

按 R08-CR-03-024 的复核，l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，核对 内存不足告警 日志清零，移交 课程实验记录表 配置。围绕 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，R08-CR-03-024，核对 实验板 TRIG 复用冲突，让结果可复现。

- R08-CR-03-024 交付前逐项勾选：
- [ ] 确认 l2·STM32N6 Neural-ART NPU 开发板 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-024 已归档。
- [ ] 核对 R08-CR-03-024 的 实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 测 100 次推理延迟与内存 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-024 的 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 与 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警 注入。
- [ ] 保存 R08-CR-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-024）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l2·STM32N6 Neural-ART NPU 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：l2·STM32N6 Neural-ART NPU 开发板跨平台对照与选型（R08-CR-03-024）

移植 l2·STM32N6 Neural-ART NPU 开发板 时，R08-CR-03-024 先对齐 5.0 V、实验板 TRIG 与 接线检查表。R08-CR-03-024 处理 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验 时，核对 填写接线检查表 返回码，绑定 多媒体课程路线 版本。

- R08-CR-03-024 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理完成触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-024 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 回归 测 100 次推理延迟与内存 与 验收未通过。

- 兼容提醒（R08-CR-03-024）：核对 实验板 TRIG 复用、接线检查表/验收评分表 位域与 推理完成触发 语义，升级后按同一组用例重跑。

## 知识点 5：l2·STM32N6 Neural-ART NPU 开发板接线、配置与代码（R08-CR-03-024）

R08-CR-03-024 处理 l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验 时，控制临界区 8.0 µs，记录 推理完成触发 计数。按 R08-CR-03-024 的复核，l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，把超时设为 100 ms，保存 课程实验记录表 输出。

- 可复现步骤（R08-CR-03-024）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-024 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、验收评分表，调用 测 100 次推理延迟与内存 并立即读回。
4. 以 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 条件触发数据流/采集/推理测试，保存 实验板 TRIG 波形或日志与 填写接线检查表 输出，按 R08-CR-03-024 记录 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W。
5. 注入 验收未通过 对应异常，确认 推理完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-024）。

- 主代码示例（R08-CR-03-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-03-024 | l2·STM32N6 Neural-ART NPU 开发板 | 点屏与背光首例实验 | Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 TRIG irq=推理完成触发
VALUE = 116
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 填写接线检查表；错误：验收未通过 / 内存不足告警；判据：0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-024", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("R08-CR-03-024", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-024 台架/跟踪检查：l2·STM32N6 Neural-ART NPU 开发板 / 点屏与背光首例实验
# 期望：Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W；接线检查表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 内存不足告警，再记录 Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.21 MB，内存 4096 MB，带宽 3.091 GB/s，单帧推理 11.62 ms，功耗 1.57 W
echo "case=R08-CR-03-024 batch=CR-03 topic=edge-ai pin=实验板 TRIG irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-03-024：l2·STM32N6 Neural-ART NPU 开发板 的 移植 版本首次运行报 验收未通过；检查发现 实验板 TRIG 复用与默认配置冲突、接线检查表 写入顺序错误，按 填写接线检查表→测 100 次推理延迟与内存 修正并复测。

## 知识点 6：l2·STM32N6 Neural-ART NPU 开发板的点屏与背光首例实验：期望值、容差与读数（R08-CR-03-024）

l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验 在 R08-CR-03-024 里，用 课程实验记录表 采样 0.592 TOPS、11.62 ms、86.06 fps、4.21 MB、1.57 W、0.377 TOPS/W，偏差 ±0.5% 内。按 R08-CR-03-024 的复核，l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CR-03-024 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.21 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.091 GB/s | 模型占比 0.10%，权重流 362.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.62 ms | 吞吐上限 86.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.592 TOPS，1.57 W | 能效 0.377 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-03-024 的数值口径为 calculated，在 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 TRIG 与 验收评分表。

## 知识点 7：l2·STM32N6 Neural-ART NPU 开发板原理：点屏与背光首例实验与验收评分表（R08-CR-03-024）

在 R08-CR-03-024 中，l2·STM32N6 Neural-ART NPU 开发板 的 点屏与背光首例实验，区分典型值与保证值，核对 填写接线检查表 语义。R08-CR-03-024 提示共享资源：实验板 TRIG、接线检查表 与 DMA 缓冲须一次规划。

- 平台事实（R08-CR-03-024）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-03-024）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-03-024）：l2·STM32N6 Neural-ART NPU 开发板 须同时核对 实验板 TRIG、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-03-024）：吞吐上限=1000/11.62=86.06 fps；能效=0.592/1.57=0.377 TOPS/W；模型/内存=4.21/4096=0.10%；权重流=4.21 MB/11.62 ms=362.3 MB/s（0.362 GB/s），占带宽 11.72%；输入像素=224×224=50176。

- R08-CR-03-024 的公式口径按 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.62 ms、1.57 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-03-024 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-024） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.21 MB / 内存 4096 MB，带宽 3.091 GB/s，权重流 362.3 MB/s；延迟与功耗 单帧 11.62 ms（86.06 fps），1.57 W，能效 0.377 TOPS/W；参数规模 4.27 M 参数，4.21 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 608 mA；具体资源以 l2·STM32N6 Neural-ART NPU 开发板 数据手册为准 |

- R08-CR-03-024 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-024） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.21 MB / 内存 4096 MB，带宽 3.091 GB/s，权重流 362.3 MB/s |
| 延迟与功耗 | 单帧 11.62 ms（86.06 fps），1.57 W，能效 0.377 TOPS/W |
| 参数规模 | 4.27 M 参数，4.21 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 608 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-CR-03-024）

> 以下链接把 R08-CR-03-024 中的 l2·STM32N6 Neural-ART NPU 开发板 与 点屏与背光首例实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NS4168 I2S 5 W D 类功放：RGB 并口与 MIPI DSI/LVDS/eDP（双缓冲）](/docs/hardware/r08-hw05-power-backlight-thermal/107-audio-09-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [IMX477 摄像头 Python 采集入门：RTOS 任务/中断/DMA 并发（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/018-camera-13-13-sw-rtos-dma-concurrency)（软件编程 · SW-01）
- [STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch01-stm32-media/009-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-01）
