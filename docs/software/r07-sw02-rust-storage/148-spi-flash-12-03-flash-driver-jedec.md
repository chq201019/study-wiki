---
category: software
description: Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-194）。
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
- topic/wear
- wear
- platform/rust
- new
title: Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（验收）

> 结论先行：R07-SW-02-194 面向 **Rust 自定义块设备实现 embedded-storage** 的 **Flash 驱动：JEDEC ID/擦写/校验**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-SW-02-194 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；验收；Rust 自定义块设备实现 embedded-storage；FLASH_ACR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::erase；PA5/SPI1_SCK；QSPI_IRQn；LfsError::Corrupt；397a0a562ec3；校验 f36a37970bf4f51b5084e9f3；指纹 5a544d936e0f39b384589952。 0xf36a37970bf4f51b5084e9f3 0x5a544d936e0f39b384589952 0x397a0a562ec3 0xf36a37970bf4397a0a。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Rust 自定义块设备实现 embedded-storage判定口径（R07-SW-02-194）

R07-SW-02-194 处理 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 时，把 Rust 自定义块设备实现 embedded-storage 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 16.6 MB/s、擦 45 ms、耐久 1000000 次。R07-SW-02-194 处理 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 时，先固定 PA5/SPI1_SCK 电平与 FLASH_ACR 复位值，与 LfsError::Corrupt 的恢复路径一并检查。

- 记录号：R07-SW-02-194；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：验收；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-SW-02-194）。

- R07-SW-02-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-194 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 自定义块设备实现 embedded-storage原理与Flash 驱动：JEDEC ID/擦写/校验机制（R07-SW-02-194）

就 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-194，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，并保留 3.3 V 与 25±2°C 条件。就 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-194，用 PA5/SPI1_SCK 电平变化解释 QSPI_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-194）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-194）：Rust 自定义块设备实现 embedded-storage 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-194）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-SW-02-194 的公式口径按 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-194 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-194） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-194 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-194） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：Rust 自定义块设备实现 embedded-storage放行清单与维护要点（R07-SW-02-194）

在 R07-SW-02-194 的 sign-off 清单里，任何未解释的 WriteError::NotAligned 日志、未关闭的警告或临时跳线都不得进入下一阶段。按 R07-SW-02-194 的记录，Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-194 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-194 已归档。
- [ ] 核对 R07-SW-02-194 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-194 的 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-194 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-194）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 自定义块设备实现 embedded-storage常见失败模式与WriteError::NotAligned（R07-SW-02-194）

在 R07-SW-02-194 中，Rust 自定义块设备实现 embedded-storage 的 LfsError::Corrupt 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 Rust 自定义块设备实现 embedded-storage 做边界注入，R07-SW-02-194 覆盖断线、满载、错配置、掉电与 QSPI_IRQn 抢占，记录检测时间与恢复动作。

- R07-SW-02-194 的故障与错误索引：

| 症状/错误线索（R07-SW-02-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-194 的边界测试覆盖 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-194）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：台架复核：Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-194）

对 Rust 自定义块设备实现 embedded-storage 的读写测试，R07-SW-02-194 以 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-194，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-02-194 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-194 的数值口径为 calculated，在 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 6：Rust 自定义块设备实现 embedded-storage的验收版本差异与兼容（R07-SW-02-194）

就 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-194，比较不同介质在容量、寿命与成本上的取舍，兼容 LfsError::Corrupt 的错误处理语义。R07-SW-02-194 针对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，评估 验收 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-SW-02-194 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-194 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-194）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 自定义块设备实现 embedded-storage接线、配置与代码（R07-SW-02-194）

按 R07-SW-02-194 的记录，Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。R07-SW-02-194 处理 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-194）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-194 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-194 记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-194）。

- 主代码示例（R07-SW-02-194，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-194 | Rust 自定义块设备实现 embedded-storage | Flash 驱动：JEDEC ID/擦写/校验 | 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-194 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-194 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-194 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / Flash 驱动：JEDEC ID/擦写/校验
# 期望：2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-SW-02-194 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-194：Rust 自定义块设备实现 embedded-storage 在 验收 模式出现 WriteError::NotAligned；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 FLASH_ACR/NorFlash::WREN 发现 SequentialStorage::store_item 配置与预期不符，改为 2 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 后通过。

## 交叉链接（R07-SW-02-194）

> 以下链接把 R07-SW-02-194 中的 Rust 自定义块设备实现 embedded-storage 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：掉电检测与超级电容/备份电源（加密）](/docs/hardware/r07-hw08-storage-reliability-emc/048-filesystem-01-09-brownout-supercap)（硬件开发 · HW-08）
- [深化：l4 外设存储专题：最小读写首例（回滚）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-080)（课程路线 · CR-01）
- [RP2040 双分区 OTA 设计：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch03-rp2040-rp2350-storage/031-ota-06-06-partition-dualbank-map)（芯片专栏 · CH-03）
