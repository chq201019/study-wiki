---
category: course
description: Rust 路线 Cargo 与工具链的学习计划与复盘：面向 CR-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-018）。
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
title: Rust 路线 Cargo 与工具链：学习计划与复盘（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线 Cargo 与工具链：学习计划与复盘（满盘）

> 阅读提示：R07-CR-06-018 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之文件/存储/OTA：std::fs、嵌入式存储 trait、固件升级项目」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CR-06-018 索引：study-plan-review；学习计划与复盘；满盘；Rust 路线 Cargo 与工具链；实验记录表；验收评分表；记录串口输出与波形；创建第一个 Flash 读写实验；实验板 SCK；CS 下降沿触发；验收未通过；6c90eb568e77；校验 ef56a4b2cabed2ee1abbedb6；指纹 8607d4ab2aba388781060449。 0xef56a4b2cabed2ee1abbedb6 0x8607d4ab2aba388781060449 0x6c90eb568e77 0xef56a4b2cabe6c90eb。

## 知识点 1：边界先行：Rust 路线 Cargo 与工具链的学习计划与复盘（R07-CR-06-018）

R07-CR-06-018 面向 Rust 路线 Cargo 与工具链 的 学习计划与复盘，把 Rust 路线 Cargo 与工具链 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-CR-06-018 把 Rust 路线 Cargo 与工具链 的 学习计划与复盘 拆成供电、实验板 SCK 电平、实验记录表 状态与 CS 下降沿触发 计数四层，任一层不吻合即判失败。

- 记录号：R07-CR-06-018；对象：Rust 路线 Cargo 与工具链（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验。
- 目标模式：满盘；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、实验记录表 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 同时成立（R07-CR-06-018）。

- R07-CR-06-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线 Cargo 与工具链（CR-06）：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验 |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | 实验记录表 与 验收评分表；接口调用 记录串口输出与波形 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 验收未通过；挂载失败告警 |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-018 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Rust 路线 Cargo 与工具链的学习计划与复盘（R07-CR-06-018）

从 实验记录表 位域看，R07-CR-06-018 将 Rust 路线 Cargo 与工具链 的 学习计划与复盘 归因于接口模式、块保护位与 验收评分表 使能位三项。理解 Rust 路线 Cargo 与工具链 的 学习计划与复盘 可先画时序（R07-CR-06-018）：记录串口输出与波形 触发→实验板 SCK 变化→CS 下降沿触发 置位→创建第一个 Flash 读写实验 处理并回读 实验记录表。

- 平台事实（R07-CR-06-018）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-018）：Rust 路线 Cargo 与工具链 须同时核对 实验板 SCK、实验记录表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-06-018）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CR-06-018 的公式口径按 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-06-018 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-018） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust 路线 Cargo 与工具链 数据手册为准 |

- R07-CR-06-018 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-018） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：Rust 路线 Cargo 与工具链与相邻存储方案对照（R07-CR-06-018）

在 R07-CR-06-018 的 API 对照中，Rust 路线 Cargo 与工具链 的 记录串口输出与波形 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。Rust 路线 Cargo 与工具链 的 学习计划与复盘 在 R07-CR-06-018 里，用同一组 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CR-06-018 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-018 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 回归 记录串口输出与波形 与 验收未通过。

- 兼容提醒（R07-CR-06-018）：核对 实验板 SCK 复用、实验记录表/验收评分表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：Rust 路线 Cargo 与工具链的学习计划与复盘（R07-CR-06-018）

就 Rust 路线 Cargo 与工具链 的 学习计划与复盘 而言，R07-CR-06-018，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。对 Rust 路线 Cargo 与工具链 的 学习计划与复盘，R07-CR-06-018，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-CR-06-018 交付前逐项勾选：
- [ ] 确认 Rust 路线 Cargo 与工具链 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-018 已归档。
- [ ] 核对 R07-CR-06-018 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 验收评分表，确认 记录串口输出与波形 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-018 的 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-018）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线 Cargo 与工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 路线 Cargo 与工具链的满盘台架与判据（R07-CR-06-018）

在 R07-CR-06-018 中，Rust 路线 Cargo 与工具链 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 Rust 路线 Cargo 与工具链 的 学习计划与复盘，R07-CR-06-018，同时记录 实验板 SCK 波形与 实验记录表 读回，不把计算值冒充实测波形。

- R07-CR-06-018 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-018 的数值口径为 calculated，在 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 验收评分表。

## 知识点 6：一步一验：Rust 路线 Cargo 与工具链的学习计划与复盘（R07-CR-06-018）

在 R07-CR-06-018 的 满盘 版本里，参数按 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。就 Rust 路线 Cargo 与工具链 的 学习计划与复盘 而言，R07-CR-06-018，检查 实验板 SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CR-06-018）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-018 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、验收评分表，调用 记录串口输出与波形 并立即读回。
4. 以 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-06-018 记录 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 验收未通过 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-018）。

- 主代码示例（R07-CR-06-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-06-018 | Rust 路线 Cargo 与工具链 | 学习计划与复盘 | 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 65536
PAGE_B = 256
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=验收评分表 pin=实验板 SCK irq=CS 下降沿触发；记录串口输出与波形 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 挂载失败告警；条件 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次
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
    atomic_write("r07-R07-CR-06-018.json", b'{"cid":"R07-CR-06-018","pages":%d}' % pages)
    print("R07-CR-06-018", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-018 台架/跟踪检查：Rust 路线 Cargo 与工具链 / 学习计划与复盘
# 期望：64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次；实验记录表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 挂载失败告警，再记录 64 MB SPI NOR，页 256 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CR-06-018 batch=CR-06 topic=spi-flash pin=实验板 SCK irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-06-018：满盘 验证中 Rust 路线 Cargo 与工具链 触发“验收未通过”；现场先量 3.3 V 与 实验板 SCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 CS 下降沿触发 与日志，读回 实验记录表 发现配置位未生效，修正后恢复 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次。

## 知识点 7：Rust 路线 Cargo 与工具链常见失败模式与挂载失败告警（R07-CR-06-018）

R07-CR-06-018 处理 Rust 路线 Cargo 与工具链 的 学习计划与复盘 时，用 记录串口输出与波形 返回值与日志时间戳对齐，避免反复复位掩盖根因。对 Rust 路线 Cargo 与工具链 的偶发失败，R07-CR-06-018 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-CR-06-018 的故障与错误索引：

| 症状/错误线索（R07-CR-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 SCK 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-018 的边界测试覆盖 64 MB、页 256 B、25 MHz、擦 600 ms、1000000 次 与 验收未通过 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 挂载失败告警；修复前后写回复盘表。

## 交叉链接（R07-CR-06-018）

> 以下链接把 R07-CR-06-018 中的 Rust 路线 Cargo 与工具链 与 学习计划与复盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25N01GV SPI NAND 接线：存储接口引脚与供电（校验）](/docs/hardware/r07-hw02-flash-basics/120-spi-flash-08-01-storage-pin-power)（硬件开发 · HW-02）
- [故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw07-storage-test-debug-perf/090-filesystem-09-03-flash-driver-jedec)（软件编程 · SW-07）
- [深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（芯片专栏 · CH-02）
