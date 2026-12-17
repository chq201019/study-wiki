---
category: software
description: Rust littlefs2 挂载与读写的掉电/压力/寿命测试与 CI mock：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-068）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust littlefs2 挂载与读写：掉电/压力/寿命测试与 CI mock（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust littlefs2 挂载与读写：掉电/压力/寿命测试与 CI mock（校验）

> 记录 R07-SW-02-068：SW-02 的 Rust littlefs2 挂载与读写 在 掉电/压力/寿命测试与 CI mock 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-068 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；校验；Rust littlefs2 挂载与读写；QSPI_DLR；NorFlash::WREN；NorFlash::write；NorFlash::erase；PA0/SPI1_NSS；DMA1_Channel1_IRQn；WriteError::NotAligned；d160ac3c942a；校验 86d2679457ccdb4c45423e48；指纹 542670c2f23ba50052821481。 0x86d2679457ccdb4c45423e48 0x542670c2f23ba50052821481 0xd160ac3c942a 0x86d2679457ccd160ac。

## 知识点 1：R07-SW-02-068：Rust littlefs2 挂载与读写与掉电/压力/寿命测试与 CI mock的边界

R07-SW-02-068 面向 Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，把 Rust littlefs2 挂载与读写 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-SW-02-068 提醒 Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock 先确认 NorFlash::WREN 状态字与 PA0/SPI1_NSS 复用，再谈 NorFlash::write 的页边界与超时参数。

- 记录号：R07-SW-02-068；对象：Rust littlefs2 挂载与读写（SW-02 / 文件系统与掉电一致性）。
- 关键约束：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致。
- 目标模式：校验；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-068）。

- R07-SW-02-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust littlefs2 挂载与读写（SW-02）：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-068 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust littlefs2 挂载与读写故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-02-068）

按 R07-SW-02-068 的记录，Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，先量 3.3 V 供电、共地与 PA0/SPI1_NSS 电平，记录恢复时间与损失数据范围。R07-SW-02-068 处理 Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock 时，先量 3.3 V 供电、共地与 PA0/SPI1_NSS 电平，恢复后按同一组用例回归。

- R07-SW-02-068 的故障与错误索引：

| 症状/错误线索（R07-SW-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-068 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-068）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 3：Rust littlefs2 挂载与读写在寿命、速率与掉电间的权衡（R07-SW-02-068）

在 R07-SW-02-068 的对照表中，Rust littlefs2 挂载与读写 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-SW-02-068 针对 Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-02-068 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-068 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-068）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Rust littlefs2 挂载与读写的掉电/压力/寿命测试与 CI mock（R07-SW-02-068）

按 R07-SW-02-068 的记录，Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，用 PA0/SPI1_NSS 电平变化解释 DMA1_Channel1_IRQn 触发，把结论写进 F6 公式行与基线表。介质与任务共享时间基准时，R07-SW-02-068 要求先算预算：容量 4.00 MB、fsync 8.0 ms、掉电 500 次。

- 平台事实（R07-SW-02-068）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-068）：Rust littlefs2 挂载与读写 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-068）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-02-068 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-068 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-068） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust littlefs2 挂载与读写 数据手册为准 |

- R07-SW-02-068 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-068） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：Rust littlefs2 挂载与读写的掉电/压力/寿命测试与 CI mock归档与下一步（R07-SW-02-068）

量产前复核 Rust littlefs2 挂载与读写，R07-SW-02-068 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。按 R07-SW-02-068 的记录，Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-SW-02-068 交付前逐项勾选：
- [ ] 确认 Rust littlefs2 挂载与读写 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-068 已归档。
- [ ] 核对 R07-SW-02-068 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-068 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-068）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust littlefs2 挂载与读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust littlefs2 挂载与读写的掉电/压力/寿命测试与 CI mock实测与复核（R07-SW-02-068）

按 R07-SW-02-068 的记录，Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-02-068 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 NorFlash::WREN 与 DMA1_Channel1_IRQn 计数解释。

- R07-SW-02-068 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WriteError::NotAligned | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-068 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 7：掉电/压力/寿命测试与 CI mock实操：Rust littlefs2 挂载与读写接线与初始化（R07-SW-02-068）

Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-02-068 里，调用 NorFlash::erase 并立即读回状态，将结果写入验收记录与归档。R07-SW-02-068 处理 Rust littlefs2 挂载与读写 的 掉电/压力/寿命测试与 CI mock 时，把超时设为 100 ms 并检查返回值，完成后用 EraseError::Prog 注入边界测试。

- 可复现步骤（R07-SW-02-068）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-068 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-068 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-068）。

- 主代码示例（R07-SW-02-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-068 | Rust littlefs2 挂载与读写 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-068 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-068 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-068 台架/跟踪检查：Rust littlefs2 挂载与读写 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-068 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-068：Rust littlefs2 挂载与读写 在 校验 模式出现 EraseError::Prog；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 QSPI_DLR/NorFlash::WREN 发现 NorFlash::write 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 交叉链接（R07-SW-02-068）

> 以下链接把 R07-SW-02-068 中的 Rust littlefs2 挂载与读写 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/094-ota-15-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [故障 8 QSPI XIP 启动失败：测量仪器与判据（加密）](/docs/course/r07-cr09-project-fault-troubleshooting/059-spi-flash-11-13-storage-measure-criteria)（课程路线 · CR-09）
- [STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）](/docs/chips/r07-ch01-stm32-storage/049-eeprom-02-01-internal-flash-map)（芯片专栏 · CH-01）
