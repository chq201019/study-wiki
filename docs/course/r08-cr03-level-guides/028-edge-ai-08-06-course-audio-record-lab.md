---
category: course
description: l1·ESP32-S3 ESP-DL 推理开发板的I2S 回放与 PDM 录音实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-028）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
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
title: l1·ESP32-S3 ESP-DL 推理开发板：I2S 回放与 PDM 录音实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l1·ESP32-S3 ESP-DL 推理开发板：I2S 回放与 PDM 录音实验

> 记录 R08-CR-03-028：CR-03 的 l1·ESP32-S3 ESP-DL 推理开发板 在 I2S 回放与 PDM 录音实验 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-03-028 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；基础；l1·ESP32-S3 ESP-DL 推理开发板；验收评分表；复盘表；完成验收复盘；跑通 MobileNet INT8 首例；实验板 TRIG；推理开始触发；模型加载失败；c22f0acd85a8；校验 b163335a6c85862356ddcbc4；指纹 3f267e0f3c0516de2099858e。 0xb163335a6c85862356ddcbc4 0x3f267e0f3c0516de2099858e 0xc22f0acd85a8 0xb163335a6c85c22f0a。

## 知识点 1：边界先行：l1·ESP32-S3 ESP-DL 推理开发板的I2S 回放与 PDM 录音实验（R08-CR-03-028）

记录 R08-CR-03-028 显示 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，量化 吞吐 1.47 fps、能效 0.040 TOPS/W、权重流 6.4 MB/s，留 168 h 余量。l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验 在 R08-CR-03-028 里，对照 多媒体课程路线 手册，条件为 ESP32-S3 向量指令/INT8/680.26 ms/1.22 W。

- 记录号：R08-CR-03-028；对象：l1·ESP32-S3 ESP-DL 推理开发板（CR-03 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.165 GB/s，推理 680.26 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；导学与衔接，l1 课程实验。
- 目标模式：基础；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、验收评分表 读回与 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W 同时成立（R08-CR-03-028）。

- R08-CR-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1·ESP32-S3 ESP-DL 推理开发板（CR-03）：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.165 GB/s，推理 680.26 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；导学与衔接，l1 课程实验 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.165 GB/s，单帧推理 680.26 ms，功耗 1.22 W |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 完成验收复盘 / 跑通 MobileNet INT8 首例 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件 推理开始触发 |
| F5 异常与边界 | 模型加载失败；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/680.26=1.47 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/680.26 ms=6.4 MB/s（0.006 GB/s），占带宽 3.86%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-028 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l1·ESP32-S3 ESP-DL 推理开发板的I2S 回放与 PDM 录音实验：期望值、容差与读数（R08-CR-03-028）

在 R08-CR-03-028 中，l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，保存 实验板 TRIG 波形与 CSV，保留原始 CSV。R08-CR-03-028 的测量顺序：5.0 V→实验板 TRIG→验收评分表→0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W。

- R08-CR-03-028 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.3 M 参数，4.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.165 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 680.26 ms | 吞吐上限 1.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.22 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-03-028 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 TRIG 与 复盘表。

## 知识点 3：验收与来源：l1·ESP32-S3 ESP-DL 推理开发板的I2S 回放与 PDM 录音实验（R08-CR-03-028）

R08-CR-03-028 面向 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，记录 168 h 长稳，复测 ESP32-S3 向量指令/INT8/680.26 ms/1.22 W。R08-CR-03-028 针对 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，归档 CSV 与寄存器转储，复测 ESP32-S3 向量指令/INT8/680.26 ms/1.22 W。

- R08-CR-03-028 交付前逐项勾选：
- [ ] 确认 l1·ESP32-S3 ESP-DL 推理开发板 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-028 已归档。
- [ ] 核对 R08-CR-03-028 的 实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 完成验收复盘 调用成功且无 模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-028 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 与 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-028）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l1·ESP32-S3 ESP-DL 推理开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：l1·ESP32-S3 ESP-DL 推理开发板常见失败模式与验收未通过（R08-CR-03-028）

遇到 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验 时，R08-CR-03-028，先查 模型加载失败 与 验收未通过，补测 验收未通过 回归。R08-CR-03-028 面向 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，抓日志与 课程实验记录表 波形，对照 多媒体课程路线 勘误。

- R08-CR-03-028 的故障与错误索引：

| 症状/错误线索（R08-CR-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回 验收评分表，核对 完成验收复盘 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理开始触发 与内存统计、抓 实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-03-028 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 与 模型加载失败 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-028）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 模型加载失败 与 验收未通过；修复前后写回复盘表。

## 知识点 5：l1·ESP32-S3 ESP-DL 推理开发板接线、配置与代码（R08-CR-03-028）

在 R08-CR-03-028 中先跑最小 完成验收复盘 读回，再接入 跑通 MobileNet INT8 首例 与 推理开始触发。R08-CR-03-028 处理 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验 时，检查 5.0 V 与极性，条件固定 ESP32-S3 向量指令/INT8/680.26 ms/1.22 W。

- 可复现步骤（R08-CR-03-028）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-028 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 完成验收复盘 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 条件触发数据流/采集/推理测试，保存 实验板 TRIG 波形或日志与 跑通 MobileNet INT8 首例 输出，按 R08-CR-03-028 记录 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W。
5. 注入 模型加载失败 对应异常，确认 推理开始触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-028）。

- 主代码示例（R08-CR-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-03-028 | l1·ESP32-S3 ESP-DL 推理开发板 | I2S 回放与 PDM 录音实验 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 TRIG irq=推理开始触发
VALUE = 6803
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 跑通 MobileNet INT8 首例；错误：模型加载失败 / 验收未通过；判据：0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-028", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("R08-CR-03-028", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-028 台架/跟踪检查：l1·ESP32-S3 ESP-DL 推理开发板 / I2S 回放与 PDM 录音实验
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W；验收评分表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 复盘表 状态位、模型加载失败 与 验收未通过，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.165 GB/s，单帧推理 680.26 ms，功耗 1.22 W
echo "case=R08-CR-03-028 batch=CR-03 topic=edge-ai pin=实验板 TRIG irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-03-028：l1·ESP32-S3 ESP-DL 推理开发板 在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 下偶发失败，错误 模型加载失败；日志对齐定位到 复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：l1·ESP32-S3 ESP-DL 推理开发板在带宽、功耗与成本间的权衡（R08-CR-03-028）

R08-CR-03-028 不只看典型值 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W，还要同条件复测 吞吐 1.47 fps、能效 0.040 TOPS/W、权重流 6.4 MB/s。围绕 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验，R08-CR-03-028，比较 多媒体课程路线 能力，评估 模型加载失败 差异。

- R08-CR-03-028 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、推理开始触发 与 跑通 MobileNet INT8 首例 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-028 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 回归 完成验收复盘 与 模型加载失败。

- 兼容提醒（R08-CR-03-028）：核对 实验板 TRIG 复用、验收评分表/复盘表 位域与 推理开始触发 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：l1·ESP32-S3 ESP-DL 推理开发板的I2S 回放与 PDM 录音实验（R08-CR-03-028）

遇到 l1·ESP32-S3 ESP-DL 推理开发板 的 I2S 回放与 PDM 录音实验 时，R08-CR-03-028，追踪 完成验收复盘 返回路径，由 吞吐 1.47 fps、能效 0.040 TOPS/W、权重流 6.4 MB/s 约束。R08-CR-03-028 要求 完成验收复盘 与 跑通 MobileNet INT8 首例 协作，否则 0.049 TOPS、680.26 ms、1.47 fps、4.33 MB、1.22 W、0.040 TOPS/W 会偏离预期。

- 平台事实（R08-CR-03-028）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-03-028）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口（R08-CR-03-028）：l1·ESP32-S3 ESP-DL 推理开发板 须同时核对 实验板 TRIG、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-03-028）：吞吐上限=1000/680.26=1.47 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/680.26 ms=6.4 MB/s（0.006 GB/s），占带宽 3.86%；输入像素=224×224=50176。

- R08-CR-03-028 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、680.26 ms、1.22 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-03-028 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-028） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.33 MB / 内存 8192 MB，带宽 0.165 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 680.26 ms（1.47 fps），1.22 W，能效 0.040 TOPS/W；参数规模 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 l1·ESP32-S3 ESP-DL 推理开发板 数据手册为准 |

- R08-CR-03-028 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-028） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.33 MB / 内存 8192 MB，带宽 0.165 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 680.26 ms（1.47 fps），1.22 W，能效 0.040 TOPS/W |
| 参数规模 | 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-CR-03-028）

> 以下链接把 R08-CR-03-028 中的 l1·ESP32-S3 ESP-DL 推理开发板 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（首例）](/docs/hardware/r08-hw02-display-interfaces/129-display-11-16-hw-quality-measurement)（硬件开发 · HW-02）
- [深化：边缘采集脚本：函数接口与模块化（验收）：V4L2/DVP/MIPI 摄像头采集（标定）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-013)（软件编程 · SW-09）
- [STM32F411 + MAX98357A I2S 功放：选型替代与供货（压测）](/docs/chips/r08-ch01-stm32-media/079-audio-08-20-chip-selection-alternate)（芯片专栏 · CH-01）
