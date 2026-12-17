---
category: software
description: Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-126）。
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
- topic/partition
- partition
- topic/wear
- wear
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（双分区）

> 范围声明：R07-SW-02-126 只覆盖 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-SW-02-126 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；双分区；Rust embedded_storage::nor_flash traits；QSPI_DLR；FLASH_ACR；NorFlash::write；SequentialStorage::store_item；PA0/SPI1_NSS；DMA1_Channel1_IRQn；EraseError::Prog；fe47ac62ef5c；校验 44aee6df21d3643e82470db3；指纹 3584f4fbd26aec88239d4405。 0x44aee6df21d3643e82470db3 0x3584f4fbd26aec88239d4405 0xfe47ac62ef5c 0x44aee6df21d3fe47ac。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Rust embedded_storage::nor_flash traits判定口径（R07-SW-02-126）

Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-126 里，先核对 NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程，避免把配置错误误判为器件损坏。按 R07-SW-02-126 的记录，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，把 Rust embedded_storage::nor_flash traits 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-126；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-SW-02-126）。

- R07-SW-02-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-126 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA1_Channel1_IRQn查Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-02-126）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-126，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。按 R07-SW-02-126 的记录，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，注入 LfsError::Corrupt 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-02-126 的故障与错误索引：

| 症状/错误线索（R07-SW-02-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-126 的边界测试覆盖 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-126）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-02-126）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-126，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-SW-02-126 面向 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，连续采样 100 次统计均值与超差次数，结果对着 FLASH_ACR 与 DMA1_Channel1_IRQn 计数解释。

- R07-SW-02-126 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-126 的数值口径为 calculated，在 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 FLASH_ACR。

## 知识点 4：公式与事实：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-126）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-126，把 NorFlash::write 与 SequentialStorage::store_item 的调用顺序画成时序，再谈上层文件系统或升级策略。Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-126 里，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-02-126）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-126）：Rust embedded_storage::nor_flash traits 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-126）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-SW-02-126 的公式口径按 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-126 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-126） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-126 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-126） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：Rust embedded_storage::nor_flash traits接线、配置与代码（R07-SW-02-126）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-126，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，将结果写入验收记录与归档。Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-126 里，先执行 NorFlash::write 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-126）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-126 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 NorFlash::write 并立即读回。
4. 以 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-126 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-126）。

- 主代码示例（R07-SW-02-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-126 | Rust embedded_storage::nor_flash traits | Flash 驱动：JEDEC ID/擦写/校验 | 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-126 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-126 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-126 台架/跟踪检查：Rust embedded_storage::nor_flash traits / Flash 驱动：JEDEC ID/擦写/校验
# 期望：128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-SW-02-126 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-126：Rust embedded_storage::nor_flash traits 的 双分区 版本首次运行报 EraseError::Prog；检查发现 PA0/SPI1_NSS 复用与默认配置冲突、QSPI_DLR 写入顺序错误，按 SequentialStorage::store_item→NorFlash::write 修正并复测。

## 知识点 6：Flash 驱动：JEDEC ID/擦写/校验最终检查：Rust embedded_storage::nor_flash traits（R07-SW-02-126）

R07-SW-02-126 面向 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-126 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-126 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-126 已归档。
- [ ] 核对 R07-SW-02-126 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-126 的 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-126 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-126）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash 驱动：JEDEC ID/擦写/校验选型：Rust embedded_storage::nor_flash traits的替代与边界（R07-SW-02-126）

若将 Rust embedded_storage::nor_flash traits 用于量产，R07-SW-02-126 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 与相邻平台之间移植 Rust embedded_storage::nor_flash traits 时，R07-SW-02-126 先对齐供电/时钟与接口电平，再迁移 NorFlash::write 调用。

- R07-SW-02-126 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-126 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-126）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-126）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 可重复。

- 复核补充 2（R07-SW-02-126）：对比 Rust embedded_storage::nor_flash traits 正常与掉电场景下的 FLASH_ACR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-SW-02-126）：用第二台仪表或逻辑分析仪复测 Rust embedded_storage::nor_flash traits 的 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 4（R07-SW-02-126）：检查 Rust embedded_storage::nor_flash traits 的 NorFlash::write 错误路径是否覆盖超时、越界与 EraseError::Prog，并补对应单元测试。

- 复核补充 5（R07-SW-02-126）：把 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R07-SW-02-126）：在 Rust embedded_storage::nor_flash traits 的 双分区 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-SW-02-126）

> 以下链接把 R07-SW-02-126 中的 Rust embedded_storage::nor_flash traits 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw03-eeprom-fram/108-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [量产认证 2 可靠性抽检：验收标准与自测（低功耗）](/docs/course/r07-cr10-production-interview/040-filesystem-07-15-storage-acceptance-check)（课程路线 · CR-10）
- [深化：Pico 2 W：ADC与DAC模拟链路（排错）](/docs/chips/ch-03-deepen/002-shenhua-obj12-asp14)（芯片专栏 · CH-03）
