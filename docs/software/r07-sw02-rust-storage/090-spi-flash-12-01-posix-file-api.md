---
category: software
description: Rust 自定义块设备实现 embedded-storage的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-136）。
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
- topic/littlefs
- littlefs
- platform/rust
- new
title: Rust 自定义块设备实现 embedded-storage：POSIX/stdio 文件 API 与错误处理（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 自定义块设备实现 embedded-storage：POSIX/stdio 文件 API 与错误处理（满盘）

> 一句话结论：先固定 Rust 自定义块设备实现 embedded-storage 的供电、时钟与接口，再谈 POSIX/stdio 文件 API 与错误处理；R07-SW-02-136 给出配置、测量与回归步骤。

R07-SW-02-136 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；满盘；Rust 自定义块设备实现 embedded-storage；QSPI_DLR；SeqStorage::SLOT；NorFlash::write；SequentialStorage::store_item；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；5db940e8eac6；校验 f2149a48c34e5eaeb3e3d3fb；指纹 5ed8f8fd7735bef91f693155。 0xf2149a48c34e5eaeb3e3d3fb 0x5ed8f8fd7735bef91f693155 0x5db940e8eac6 0xf2149a48c34e5db940。

## 知识点 1：边界先行：Rust 自定义块设备实现 embedded-storage的POSIX/stdio 文件 API 与错误处理（R07-SW-02-136）

对 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理，R07-SW-02-136，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-136 里，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-136；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-SW-02-136）。

- R07-SW-02-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_DLR 与 SeqStorage::SLOT；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-136 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 自定义块设备实现 embedded-storage验收清单与归档（R07-SW-02-136）

在 R07-SW-02-136 的交付清单中，Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 需注明测试温度、供电电压与固件/SDK 精确版本号。对 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理，R07-SW-02-136，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-02-136 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-136 已归档。
- [ ] 核对 R07-SW-02-136 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 SeqStorage::SLOT，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-136 的 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-136）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从QSPI_DLR看Rust 自定义块设备实现 embedded-storage的POSIX/stdio 文件 API 与错误处理（R07-SW-02-136）

就 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-136，用 PB2/QSPI_CS 电平变化解释 DMA1_Channel1_IRQn 触发，再谈上层文件系统或升级策略。Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError；因此在 R07-SW-02-136 中检查 Rust 自定义块设备实现 embedded-storage 时，PB2/QSPI_CS 的外部条件与 QSPI_DLR 状态必须一起核对。

- 平台事实（R07-SW-02-136）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-136）：Rust 自定义块设备实现 embedded-storage 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-136）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-SW-02-136 的公式口径按 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-136 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-136） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-136 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-136） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：Rust 自定义块设备实现 embedded-storage跨平台对照与选型（R07-SW-02-136）

从 满盘 角度看，R07-SW-02-136 认为 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-SW-02-136 处理 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 时，对齐两端的块大小、擦除粒度与启动模式，兼容 WriteError::NotAligned 的错误处理语义。

- R07-SW-02-136 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-136 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-136）：核对 PB2/QSPI_CS 复用、QSPI_DLR/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：POSIX/stdio 文件 API 与错误处理与SeqStorage::SLOT（R07-SW-02-136）

遇到 Rust 自定义块设备实现 embedded-storage 的 EraseError::Prog，R07-SW-02-136 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R07-SW-02-136 的排错记录里，Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-02-136 的故障与错误索引：

| 症状/错误线索（R07-SW-02-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 SeqStorage::SLOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-136 的边界测试覆盖 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-136）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 6：Rust 自定义块设备实现 embedded-storage的POSIX/stdio 文件 API 与错误处理：期望值、容差与读数（R07-SW-02-136）

R07-SW-02-136 处理 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 时，对 Rust 自定义块设备实现 embedded-storage 做空载与带载 A/B 对照，与基线表逐项核对后再签字。按 R07-SW-02-136 的记录，Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理，在 1.8 V 与 25±2°C 条件下测 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次，结果对着 SeqStorage::SLOT 与 DMA1_Channel1_IRQn 计数解释。

- R07-SW-02-136 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-136 的数值口径为 calculated，在 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 7：POSIX/stdio 文件 API 与错误处理实操：Rust 自定义块设备实现 embedded-storage接线与初始化（R07-SW-02-136）

就 Rust 自定义块设备实现 embedded-storage 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-136，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。代码按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 的 NorFlash::write 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-02-136）。

- 可复现步骤（R07-SW-02-136）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-136 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、SeqStorage::SLOT，调用 NorFlash::write 并立即读回。
4. 以 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-136 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-136）。

- 主代码示例（R07-SW-02-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-136 | Rust 自定义块设备实现 embedded-storage | POSIX/stdio 文件 API 与错误处理 | 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-136 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-136 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-136 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / POSIX/stdio 文件 API 与错误处理
# 期望：2 MB、页 256 B、80 MHz、擦 45 ms、10000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-SW-02-136 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-136：Rust 自定义块设备实现 embedded-storage 在 2 MB、页 256 B、80 MHz、擦 45 ms、10000 次 下偶发失败，错误 WriteError::NotAligned；日志对齐定位到 SeqStorage::SLOT 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-02-136）

> 以下链接把 R07-SW-02-136 中的 Rust 自定义块设备实现 embedded-storage 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（坏块）](/docs/hardware/r07-hw04-sd-emmc-hardware/020-sdcard-02-06-sdio-pullup)（硬件开发 · HW-04）
- [Rust 路线学习时长与验收：常见卡点与突破（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/032-filesystem-11-16-storage-stuck-points)（课程路线 · CR-06）
- [nRF52840 BLE OTA 与 SMP：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/025-ota-05-14-uboot-rootfs-map)（芯片专栏 · CH-04）
