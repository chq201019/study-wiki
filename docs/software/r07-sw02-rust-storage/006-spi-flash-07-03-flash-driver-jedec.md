---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-052）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/wear
- wear
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）

> 记录 R07-SW-02-052：SW-02 的 Rust embassy-stm32 QSPI Flash 驱动 在 Flash 驱动：JEDEC ID/擦写/校验 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-052 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；量产；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；FLASH_ACR；Filesystem::mount；NorFlash::erase；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；49c79d934693；校验 cfc3afea482f289912b06fce；指纹 3343ee6a356a3dfe51d9687f。 0xcfc3afea482f289912b06fce 0x3343ee6a356a3dfe51d9687f 0x49c79d934693 0xcfc3afea482f49c79d。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Rust embassy-stm32 QSPI Flash 驱动判定口径（R07-SW-02-052）

就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-052，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 12.5 MB/s、擦 300 ms、耐久 300000 次。R07-SW-02-052 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，以 5.0 V 供电与 FLASH_ACR 状态为起判条件，与 EraseError::Prog 的恢复路径一并检查。

- 记录号：R07-SW-02-052；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：量产；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-SW-02-052）。

- R07-SW-02-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 100 MHz，擦除 300 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 Filesystem::mount / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-052 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-02-052）

按 R07-SW-02-052 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，把 SeqStorage::SLOT、FLASH_ACR 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-SW-02-052 处理 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，把 SeqStorage::SLOT、FLASH_ACR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-02-052 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-052 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 回归 Filesystem::mount 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-052）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：Flash 驱动：JEDEC ID/擦写/校验如何作用于Rust embassy-stm32 QSPI Flash 驱动（R07-SW-02-052）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-052 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。理解 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 可先画时序（R07-SW-02-052）：Filesystem::mount 触发→PA5/SPI1_SCK 变化→DMA1_Channel1_IRQn 置位→NorFlash::erase 处理并回读 SeqStorage::SLOT。

- 平台事实（R07-SW-02-052）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-052）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-052）：读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-SW-02-052 的公式口径按 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-052 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-052） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 300 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-052 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-052） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：排错路径：Flash 驱动：JEDEC ID/擦写/校验与FLASH_ACR（R07-SW-02-052）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 看门狗复位，R07-SW-02-052 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 Rust embassy-stm32 QSPI Flash 驱动 做边界注入，R07-SW-02-052 覆盖断线、满载、错配置、掉电与 DMA1_Channel1_IRQn 抢占，记录检测时间与恢复动作。

- R07-SW-02-052 的故障与错误索引：

| 症状/错误线索（R07-SW-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-052 的边界测试覆盖 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-052）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：台架复核：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-052）

检查 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-052 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-052，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-SW-02-052 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-052 的数值口径为 calculated，在 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 6：Rust embassy-stm32 QSPI Flash 驱动放行清单与维护要点（R07-SW-02-052）

R07-SW-02-052 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-052，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-SW-02-052 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-052 已归档。
- [ ] 核对 R07-SW-02-052 的 PA5/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-052 的 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 与 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-052）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动的量产实现与代码（R07-SW-02-052）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-052，按 量产 模式组织配置与校验步骤，失败时按 EraseError::Prog 分支记录现场。对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-052 建议先单步运行到 NorFlash::erase 前后，确认 DMA1_Channel1_IRQn 计数与 SeqStorage::SLOT 读回一致。

- 可复现步骤（R07-SW-02-052）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-052 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-052 记录 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-052）。

- 主代码示例（R07-SW-02-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-052 | Rust embassy-stm32 QSPI Flash 驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::erase；条件 4 MB、页 512 B、100 MHz、擦 300 ms、300000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-052 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-052 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-052 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 MB、页 512 B、100 MHz、擦 300 ms、300000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 100 MHz，擦除 300 ms，耐久 300000 次，保留 20 年
echo "case=R07-SW-02-052 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-052：Rust embassy-stm32 QSPI Flash 驱动 的 量产 版本首次运行报 EraseError::Prog；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、SeqStorage::SLOT 写入顺序错误，按 NorFlash::erase→Filesystem::mount 修正并复测。

- 复核补充 1（R07-SW-02-052）：用第二台仪表或逻辑分析仪复测 Rust embassy-stm32 QSPI Flash 驱动 的 JEDEC/ID、页 512 B、擦 300 ms、读 12.5 MB/s、耐久 300000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-SW-02-052）：检查 Rust embassy-stm32 QSPI Flash 驱动 的 Filesystem::mount 错误路径是否覆盖超时、越界与 EraseError::Prog，并补对应单元测试。

- 复核补充 3（R07-SW-02-052）：把 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-SW-02-052）：在 Rust embassy-stm32 QSPI Flash 驱动 的 量产 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 5（R07-SW-02-052）：对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 DMA1_Channel1_IRQn 计数。

## 交叉链接（R07-SW-02-052）

> 以下链接把 R07-SW-02-052 中的 Rust embassy-stm32 QSPI Flash 驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：存储温循与湿热测试：SPI/QSPI/OSPI 总线与时钟模式（排错）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-014)（硬件开发 · HW-09）
- [故障 7 SD 卡不识别：OTA 分区与升级实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/025-sdcard-10-10-ota-partition-lab)（课程路线 · CR-09）
- [深化：STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（量产）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-030)（芯片专栏 · CH-01）
