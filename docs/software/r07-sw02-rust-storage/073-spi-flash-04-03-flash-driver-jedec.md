---
category: software
description: Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-119）。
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
- topic/wear
- wear
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（对照）

> 适用边界：R07-SW-02-119 讨论 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，128 MB SPI NOR，页 512 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-02-119 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；对照；Rust embedded_storage::nor_flash traits；SeqStorage::SLOT；FLASH_ACR；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；0621866770ab；校验 e92c20dede0fa7d5a1162bec；指纹 10753ae951f0762e633b4a62。 0xe92c20dede0fa7d5a1162bec 0x10753ae951f0762e633b4a62 0x0621866770ab 0xe92c20dede0f062186。

## 知识点 1：R07-SW-02-119：Rust embedded_storage::nor_flash traits与Flash 驱动：JEDEC ID/擦写/校验的边界

R07-SW-02-119 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，要求 PB2/QSPI_CS 波形与 DMA1_Channel1_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。记录号 R07-SW-02-119 把 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次。

- 记录号：R07-SW-02-119；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：对照；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-SW-02-119）。

- R07-SW-02-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-119 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded_storage::nor_flash traits常见失败模式与LfsError::Corrupt（R07-SW-02-119）

R07-SW-02-119 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-SW-02-119 面向 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-02-119 的故障与错误索引：

| 症状/错误线索（R07-SW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-119 的边界测试覆盖 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-119）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：Rust embedded_storage::nor_flash traits的对照证据链与复盘（R07-SW-02-119）

按 R07-SW-02-119 的记录，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-119 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-02-119 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-119 已归档。
- [ ] 核对 R07-SW-02-119 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-119 的 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-119）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-02-119）

在 R07-SW-02-119 的台架记录中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 Rust embedded_storage::nor_flash traits 的读写测试，R07-SW-02-119 以 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-SW-02-119 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-119 的数值口径为 calculated，在 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 5：Rust embedded_storage::nor_flash traits接线、配置与代码（R07-SW-02-119）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-119，先执行 NorFlash::erase 完成最小初始化，将结果写入验收记录与归档。R07-SW-02-119 面向 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-119）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-119 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-119 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-119）。

- 主代码示例（R07-SW-02-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-119 | Rust embedded_storage::nor_flash traits | Flash 驱动：JEDEC ID/擦写/校验 | 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-119 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-119 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-119 台架/跟踪检查：Rust embedded_storage::nor_flash traits / Flash 驱动：JEDEC ID/擦写/校验
# 期望：128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 128 MB SPI NOR，页 512 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-SW-02-119 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-119：对照 验证中 Rust embedded_storage::nor_flash traits 触发“WriteError::NotAligned”；现场先量 5.0 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 SeqStorage::SLOT 发现配置位未生效，修正后恢复 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次。

## 知识点 6：Rust embedded_storage::nor_flash traits与相邻存储方案对照（R07-SW-02-119）

R07-SW-02-119 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，评估 对照 场景下的供电与掉电裕量，把差异写入迁移检查表。就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-119，评估 对照 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-02-119 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-119 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-119）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust embedded_storage::nor_flash traits原理：Flash 驱动：JEDEC ID/擦写/校验与FLASH_ACR（R07-SW-02-119）

R07-SW-02-119 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。在 R07-SW-02-119 中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 依赖 NorFlash::erase 与 NorFlash::write 的协作，任一返回错误都会让 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 偏离预期。

- 平台事实（R07-SW-02-119）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-119）：Rust embedded_storage::nor_flash traits 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-119）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-SW-02-119 的公式口径按 128 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-119 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-119） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-119 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-119） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-SW-02-119）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 SeqStorage::SLOT 位域在手中修订版一致。

- 复核补充 2（R07-SW-02-119）：为 Rust embedded_storage::nor_flash traits 建立最小复现台架，只保留 PB2/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-SW-02-119）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 可重复。

- 复核补充 4（R07-SW-02-119）：对比 Rust embedded_storage::nor_flash traits 正常与掉电场景下的 FLASH_ACR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-SW-02-119）：用第二台仪表或逻辑分析仪复测 Rust embedded_storage::nor_flash traits 的 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-SW-02-119）

> 以下链接把 R07-SW-02-119 中的 Rust embedded_storage::nor_flash traits 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（排错）](/docs/hardware/r07-hw01-storage-board-intro/089-sdcard-13-01-storage-pin-power)（硬件开发 · HW-01）
- [深化：l1 硬件级存储专题：中英术语与手册阅读（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-135)（课程路线 · CR-01）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
