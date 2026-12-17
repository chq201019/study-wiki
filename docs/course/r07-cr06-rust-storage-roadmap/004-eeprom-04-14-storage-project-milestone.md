---
category: course
description: Rust 路线第 4 站 sequential-storage的项目里程碑与作品：面向 CR-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-004）。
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
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/course
- new
title: Rust 路线第 4 站 sequential-storage：项目里程碑与作品（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线第 4 站 sequential-storage：项目里程碑与作品（排错）

> 先看结论：Rust 路线第 4 站 sequential-storage 做 项目里程碑与作品 时，先量 实验板 SCK 与 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次，再读 接线检查表/实验记录表 确认配置已生效（R07-CR-06-004）。

R07-CR-06-004 索引：storage-project-milestone；项目里程碑与作品；排错；Rust 路线第 4 站 sequential-storage；接线检查表；实验记录表；创建第一个 Flash 读写实验；完成掉电测试 100 次；实验板 SCK；掉电测试触发；验收未通过；611d682cf927；校验 843156b535b814e92656da64；指纹 6d9b36328a2ebe6edfcd5592。 0x843156b535b814e92656da64 0x6d9b36328a2ebe6edfcd5592 0x611d682cf927 0x843156b535b8611d68。

## 知识点 1：边界先行：Rust 路线第 4 站 sequential-storage的项目里程碑与作品（R07-CR-06-004）

在 R07-CR-06-004 中，Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品，把 项目里程碑与作品 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-CR-06-004 将 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 实验记录表 与 掉电测试触发 的具体证据。

- 记录号：R07-CR-06-004；对象：Rust 路线第 4 站 sequential-storage（CR-06 / EEPROM/FRAM 与配置存储）。
- 关键约束：键值存储 16 B 键 32 B 值、DoubleWord 迭代器、磨损均衡、掉电恢复旧值。
- 目标模式：排错；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、接线检查表 读回与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-CR-06-004）。

- R07-CR-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线第 4 站 sequential-storage（CR-06）：键值存储 16 B 键 32 B 值、DoubleWord 迭代器、磨损均衡、掉电恢复旧值 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | 接线检查表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-004 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Rust 路线第 4 站 sequential-storage的项目里程碑与作品（R07-CR-06-004）

在 R07-CR-06-004 的 sign-off 清单里，任何未解释的 接线错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。R07-CR-06-004 针对 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CR-06-004 交付前逐项勾选：
- [ ] 确认 Rust 路线第 4 站 sequential-storage 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-004 已归档。
- [ ] 核对 R07-CR-06-004 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-004 的 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-004）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线第 4 站 sequential-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust 路线第 4 站 sequential-storage：故障定位与保护动作（R07-CR-06-004）

在 R07-CR-06-004 中，Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品，用 创建第一个 Flash 读写实验 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-CR-06-004 处理 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 时，先量 3.3 V 供电、共地与 实验板 SCK 电平，恢复后按同一组用例回归。

- R07-CR-06-004 的故障与错误索引：

| 症状/错误线索（R07-CR-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-004 的边界测试覆盖 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 4：公式与事实：Rust 路线第 4 站 sequential-storage的项目里程碑与作品（R07-CR-06-004）

Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 在 R07-CR-06-004 里，把 键值存储 16 B 键 32 B 值、DoubleWord 迭代器、磨损均衡、掉电恢复旧值 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。就 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 而言，R07-CR-06-004，从 接线检查表 与 实验记录表 的状态位入手，这样能解释 验收未通过 的出现条件。

- 平台事实（R07-CR-06-004）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-06-004）：Rust 路线第 4 站 sequential-storage 须同时核对 实验板 SCK、接线检查表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-06-004）：页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-CR-06-004 的公式口径按 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-06-004 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-004） | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 路线第 4 站 sequential-storage 数据手册为准 |

- R07-CR-06-004 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-004） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：Rust 路线第 4 站 sequential-storage的排错版本差异与兼容（R07-CR-06-004）

R07-CR-06-004 处理 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 时，评估 排错 场景下的供电与掉电裕量，记录替代料批次与供货周期。若将 Rust 路线第 4 站 sequential-storage 用于量产，R07-CR-06-004 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CR-06-004 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、掉电测试触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-004 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 回归 创建第一个 Flash 读写实验 与 验收未通过。

- 兼容提醒（R07-CR-06-004）：核对 实验板 SCK 复用、接线检查表/实验记录表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线第 4 站 sequential-storage的排错实现与代码（R07-CR-06-004）

Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 在 R07-CR-06-004 里，先执行 创建第一个 Flash 读写实验 完成最小初始化，将结果写入验收记录与归档。Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 在 R07-CR-06-004 里，检查 实验板 SCK 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-CR-06-004）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-004 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-06-004 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-004）。

- 主代码示例（R07-CR-06-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-06-004 | Rust 路线第 4 站 sequential-storage | 项目里程碑与作品 | 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 32
PAGE_B = 128
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=实验记录表 pin=实验板 SCK irq=掉电测试触发；创建第一个 Flash 读写实验 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次
    if pages <= 0:
        raise OSError("验收未通过")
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
    atomic_write("r07-R07-CR-06-004.json", b'{"cid":"R07-CR-06-004","pages":%d}' % pages)
    print("R07-CR-06-004", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-004 台架/跟踪检查：Rust 路线第 4 站 sequential-storage / 项目里程碑与作品
# 期望：32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次；接线检查表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 接线错误，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-CR-06-004 batch=CR-06 topic=eeprom pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-06-004：排错 验证中 Rust 路线第 4 站 sequential-storage 触发“验收未通过”；现场先量 3.3 V 与 实验板 SCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 接线检查表 发现配置位未生效，修正后恢复 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次。

## 知识点 7：台架复核：Rust 路线第 4 站 sequential-storage的项目里程碑与作品（R07-CR-06-004）

R07-CR-06-004 处理 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 时，对 Rust 路线第 4 站 sequential-storage 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-CR-06-004 处理 Rust 路线第 4 站 sequential-storage 的 项目里程碑与作品 时，同时记录 实验板 SCK 波形与 接线检查表 读回，测量时长不少于 30 min。

- R07-CR-06-004 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CR-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 验收未通过 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CR-06-004 的数值口径为 calculated，在 32 KB、页 128 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 实验记录表。

## 交叉链接（R07-CR-06-004）

> 以下链接把 R07-CR-06-004 中的 Rust 路线第 4 站 sequential-storage 与 项目里程碑与作品 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 开发板 eMMC/SD/SPI NOR：恢复按键/状态指示/看门狗配合（双分区）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-046)（硬件开发 · HW-01）
- [Python mmap 与 struct 解析固件：POSIX/stdio 文件 API 与错误处理（双分区）](/docs/software/r07-sw01-file-storage-programming/014-ota-10-01-posix-file-api)（软件编程 · SW-01）
- [RP2040 XIP Flash 与缓存：擦写时间与性能基线（坏块）](/docs/chips/r07-ch03-rp2040-rp2350-storage/006-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-03）
