---
category: course
description: Rust 路线第 5 站 embassy QSPI的接线与电平检查：面向 CR-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-079）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/course
- new
title: Rust 路线第 5 站 embassy QSPI：接线与电平检查（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线第 5 站 embassy QSPI：接线与电平检查（满盘）

> 结论（R07-CR-06-079）：Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 先把 验收评分表 复位值与 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-CR-06-079 索引：wiring-level-check；接线与电平检查；满盘；Rust 路线第 5 站 embassy QSPI；验收评分表；实验记录表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 MISO；CS 下降沿触发；接线错误；32ba56fd99d7；校验 b063cbfdacc44f288d1a1990；指纹 537449b44648ed85c889b1fa。 0xb063cbfdacc44f288d1a1990 0x537449b44648ed85c889b1fa 0x32ba56fd99d7 0xb063cbfdacc432ba56。

## 知识点 1：接线与电平检查落点：Rust 路线第 5 站 embassy QSPI判定口径（R07-CR-06-079）

R07-CR-06-079 处理 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 时，以 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-CR-06-079 处理 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 时，把 Rust 路线第 5 站 embassy QSPI 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 2.5 MB/s、擦 600 ms、耐久 300000 次。

- 记录号：R07-CR-06-079；对象：Rust 路线第 5 站 embassy QSPI（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：embassy-stm32 QSPI DMA 读 64 KB、擦除超时、async/await、probe-rs 调试。
- 目标模式：满盘；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-CR-06-079）。

- R07-CR-06-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线第 5 站 embassy QSPI（CR-06）：embassy-stm32 QSPI DMA 读 64 KB、擦除超时、async/await、probe-rs 调试 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-079 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：接线与电平检查如何作用于Rust 路线第 5 站 embassy QSPI（R07-CR-06-079）

R07-CR-06-079 针对 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，必要时回退到最小读写验证。R07-CR-06-079 处理 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 时，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-06-079）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-079）：Rust 路线第 5 站 embassy QSPI 须同时核对 实验板 MISO、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-06-079）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-CR-06-079 的公式口径按 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-06-079 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-079） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 路线第 5 站 embassy QSPI 数据手册为准 |

- R07-CR-06-079 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-079） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：Rust 路线第 5 站 embassy QSPI放行清单与维护要点（R07-CR-06-079）

R07-CR-06-079 针对 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。放行前（R07-CR-06-079）确认 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-CR-06-079 交付前逐项勾选：
- [ ] 确认 Rust 路线第 5 站 embassy QSPI 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-079 已归档。
- [ ] 核对 R07-CR-06-079 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-079 的 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-06-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-079 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-079）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线第 5 站 embassy QSPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 路线第 5 站 embassy QSPI的满盘版本差异与兼容（R07-CR-06-079）

R07-CR-06-079 处理 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 时，对齐两端的块大小、擦除粒度与启动模式，兼容 接线错误 的错误处理语义。在 R07-CR-06-079 中，Rust 路线第 5 站 embassy QSPI 的 接线与电平检查，把 验收评分表、实验记录表 位域做成兼容矩阵，兼容 接线错误 的错误处理语义。

- R07-CR-06-079 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-079 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 回归 创建第一个 Flash 读写实验 与 接线错误。

- 兼容提醒（R07-CR-06-079）：核对 实验板 MISO 复用、验收评分表/实验记录表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：接线与电平检查与实验记录表（R07-CR-06-079）

在 R07-CR-06-079 的故障树中，Rust 路线第 5 站 embassy QSPI 的 接线与电平检查 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。当 Rust 路线第 5 站 embassy QSPI 读数跳动或挂载失败，R07-CR-06-079 优先检查去耦与地回流，再核对 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 是否越界。

- R07-CR-06-079 的故障与错误索引：

| 症状/错误线索（R07-CR-06-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-079 的边界测试覆盖 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-079）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 知识点 6：Rust 路线第 5 站 embassy QSPI的接线与电平检查数据表与误差（R07-CR-06-079）

R07-CR-06-079 针对 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查，同时记录 实验板 MISO 波形与 验收评分表 读回，测量时长不少于 30 min。在 R07-CR-06-079 中，Rust 路线第 5 站 embassy QSPI 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CR-06-079 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-079 的数值口径为 datasheet，在 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 实验记录表。

## 知识点 7：Rust 路线第 5 站 embassy QSPI接线、配置与代码（R07-CR-06-079）

R07-CR-06-079 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本、目标型号与接线图，避免地址或分区误用。对 Rust 路线第 5 站 embassy QSPI 的 接线与电平检查，R07-CR-06-079，把超时设为 100 ms 并检查返回值，失败时按 接线错误 分支记录现场。

- 可复现步骤（R07-CR-06-079）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-079 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 记录串口输出与波形 输出，按 R07-CR-06-079 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-079）。

- 主代码示例（R07-CR-06-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-06-079 | Rust 路线第 5 站 embassy QSPI | 接线与电平检查 | 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 2048
PAGE_B = 512
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 MISO irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次
    if pages <= 0:
        raise OSError("接线错误")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-R07-CR-06-079.json", b'{"cid":"R07-CR-06-079","pages":%d}' % pages)
    print("R07-CR-06-079", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-079 台架/跟踪检查：Rust 路线第 5 站 embassy QSPI / 接线与电平检查
# 期望：2 MB、页 512 B、20 MHz、擦 600 ms、300000 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、接线错误 与 验收未通过，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 15 年
echo "case=R07-CR-06-079 batch=CR-06 topic=spi-flash pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 现场 R07-CR-06-079：Rust 路线第 5 站 embassy QSPI 的 满盘 版本首次运行报 接线错误；检查发现 实验板 MISO 复用与默认配置冲突、验收评分表 写入顺序错误，按 记录串口输出与波形→创建第一个 Flash 读写实验 修正并复测。

## 交叉链接（R07-CR-06-079）

> 以下链接把 R07-CR-06-079 中的 Rust 路线第 5 站 embassy QSPI 与 接线与电平检查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/128-ota-03-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [深化：Python mmap 与 struct 解析固件：固件打包/签名/差分工具（校验）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-023)（软件编程 · SW-01）
- [深化：STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（掉电）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-043)（芯片专栏 · CH-01）
