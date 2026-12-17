---
category: course
description: Rust 路线 Cargo 与工具链的存储概念与术语表：面向 CR-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-022）。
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
- platform/course
- new
title: Rust 路线 Cargo 与工具链：存储概念与术语表（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线 Cargo 与工具链：存储概念与术语表（量产）

> 工程提醒：R07-CR-06-022 要求同时留存固件/SDK 版本、8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 的测量证据。

R07-CR-06-022 索引：storage-concepts-terms；存储概念与术语表；量产；Rust 路线 Cargo 与工具链；实验记录表；接线检查表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 SCK；CS 下降沿触发；接线错误；551970caf6d9；校验 b2b85b727b1f1b36d20b0016；指纹 4a53324294fc255e211d79ab。 0xb2b85b727b1f1b36d20b0016 0x4a53324294fc255e211d79ab 0x551970caf6d9 0xb2b85b727b1f551970。

## 知识点 1：存储概念与术语表落点：Rust 路线 Cargo 与工具链判定口径（R07-CR-06-022）

Rust 路线 Cargo 与工具链 的 存储概念与术语表 在 R07-CR-06-022 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。R07-CR-06-022 处理 Rust 路线 Cargo 与工具链 的 存储概念与术语表 时，把 Rust 路线 Cargo 与工具链 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 2.5 MB/s、擦 1200 ms、耐久 1000000 次。

- 记录号：R07-CR-06-022；对象：Rust 路线 Cargo 与工具链（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验。
- 目标模式：量产；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、实验记录表 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-CR-06-022）。

- R07-CR-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线 Cargo 与工具链（CR-06）：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-022 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Rust 路线 Cargo 与工具链的存储概念与术语表（R07-CR-06-022）

按 R07-CR-06-022 的记录，Rust 路线 Cargo 与工具链 的 存储概念与术语表，按 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 写入 实验记录表 与 接线检查表，将结果写入验收记录与归档。代码按 存储课程路线（实验与验收记录） 的 创建第一个 Flash 读写实验 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CR-06-022）。

- 可复现步骤（R07-CR-06-022）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-022 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、接线检查表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 记录串口输出与波形 输出，按 R07-CR-06-022 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-022）。

- 主代码示例（R07-CR-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-06-022 | Rust 路线 Cargo 与工具链 | 存储概念与术语表 | 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8192
PAGE_B = 256
BLOCK_B = 131072
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=接线检查表 pin=实验板 SCK irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次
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
    atomic_write("r07-R07-CR-06-022.json", b'{"cid":"R07-CR-06-022","pages":%d}' % pages)
    print("R07-CR-06-022", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-022 台架/跟踪检查：Rust 路线 Cargo 与工具链 / 存储概念与术语表
# 期望：8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次；实验记录表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 挂载失败告警，再记录 8 MB SPI NOR，页 256 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-CR-06-022 batch=CR-06 topic=spi-flash pin=实验板 SCK irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障 R07-CR-06-022：Rust 路线 Cargo 与工具链 的 存储概念与术语表 出现 接线错误，复现条件 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次；保存 接线检查表 状态与 实验板 SCK 波形后排除外围，确认 创建第一个 Flash 读写实验 返回值被忽略，补错误检查后通过。

## 知识点 3：Rust 路线 Cargo 与工具链的存储概念与术语表数据表与误差（R07-CR-06-022）

按 R07-CR-06-022 的记录，Rust 路线 Cargo 与工具链 的 存储概念与术语表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。就 Rust 路线 Cargo 与工具链 的 存储概念与术语表 而言，R07-CR-06-022，对 Rust 路线 Cargo 与工具链 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CR-06-022 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-022 的数值口径为 calculated，在 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 接线检查表。

## 知识点 4：验收与来源：Rust 路线 Cargo 与工具链的存储概念与术语表（R07-CR-06-022）

维护窗口内复核 Rust 路线 Cargo 与工具链 的 存储概念与术语表，R07-CR-06-022 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-CR-06-022 面向 Rust 路线 Cargo 与工具链 的 存储概念与术语表，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CR-06-022 交付前逐项勾选：
- [ ] 确认 Rust 路线 Cargo 与工具链 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-022 已归档。
- [ ] 核对 R07-CR-06-022 的 实验板 SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 创建第一个 Flash 读写实验 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-022 的 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-022）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线 Cargo 与工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 路线 Cargo 与工具链原理与存储概念与术语表机制（R07-CR-06-022）

对 Rust 路线 Cargo 与工具链 的 存储概念与术语表，R07-CR-06-022 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。从机制看，课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms；这解释了 R07-CR-06-022 中 Rust 路线 Cargo 与工具链 的 存储概念与术语表 为何要同时核对 实验记录表 与 接线检查表。

- 平台事实（R07-CR-06-022）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-06-022）：Rust 路线 Cargo 与工具链 须同时核对 实验板 SCK、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-06-022）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-CR-06-022 的公式口径按 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-06-022 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-022） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 路线 Cargo 与工具链 数据手册为准 |

- R07-CR-06-022 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-022） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：存储概念与术语表选型：Rust 路线 Cargo 与工具链的替代与边界（R07-CR-06-022）

R07-CR-06-022 针对 Rust 路线 Cargo 与工具链 的 存储概念与术语表，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-CR-06-022 中比较 Rust 路线 Cargo 与工具链 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CR-06-022 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-022 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 回归 创建第一个 Flash 读写实验 与 接线错误。

- 兼容提醒（R07-CR-06-022）：核对 实验板 SCK 复用、实验记录表/接线检查表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 7：从CS 下降沿触发查Rust 路线 Cargo 与工具链的存储概念与术语表异常（R07-CR-06-022）

R07-CR-06-022 面向 Rust 路线 Cargo 与工具链 的 存储概念与术语表，先量 5.0 V 供电、共地与 实验板 SCK 电平，修复后追加一条回归测试。在 R07-CR-06-022 中，Rust 路线 Cargo 与工具链 的 存储概念与术语表，先量 5.0 V 供电、共地与 实验板 SCK 电平，恢复后按同一组用例回归。

- R07-CR-06-022 的故障与错误索引：

| 症状/错误线索（R07-CR-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 接线检查表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-022 的边界测试覆盖 8 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-022）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 交叉链接（R07-CR-06-022）

> 以下链接把 R07-CR-06-022 中的 Rust 路线 Cargo 与工具链 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EMC 基础：辐射、传导与整改顺序](/docs/hardware/pcb/05-emc-basics)（硬件开发 · HW-08）
- [Python 固件打包与签名工具：固件打包/签名/差分工具](/docs/software/r07-sw01-file-storage-programming/080-ota-11-17-firmware-package-sign)（软件编程 · SW-01）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
