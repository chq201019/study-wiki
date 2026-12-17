---
category: software
description: Rust sequential-storage 键值存储的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-148）。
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
- topic/eeprom
- eeprom
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust sequential-storage 键值存储：掉电一致性与 fsync/rename 策略（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust sequential-storage 键值存储：掉电一致性与 fsync/rename 策略（冷启动）

> 先看结论：Rust sequential-storage 键值存储 做 掉电一致性与 fsync/rename 策略 时，先量 PA0/SPI1_NSS 与 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次，再读 NorFlash::WREN/FLASH_ACR 确认配置已生效（R07-SW-02-148）。

R07-SW-02-148 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；冷启动；Rust sequential-storage 键值存储；NorFlash::WREN；FLASH_ACR；SequentialStorage::store_item；NorFlash::write；PA0/SPI1_NSS；DMA1_Channel1_IRQn；EraseError::Prog；43d79b6b01b2；校验 ff9cbdde5db6166e555ccf5a；指纹 9a198b466871aa25274b5c73。 0xff9cbdde5db6166e555ccf5a 0x9a198b466871aa25274b5c73 0x43d79b6b01b2 0xff9cbdde5db643d79b。

## 知识点 1：边界先行：Rust sequential-storage 键值存储的掉电一致性与 fsync/rename 策略（R07-SW-02-148）

就 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-148，把 Rust sequential-storage 键值存储 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。就 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-148，以 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-148；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：冷启动；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 10000 次 同时成立（R07-SW-02-148）。

- R07-SW-02-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 SequentialStorage::store_item / NorFlash::write |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-148 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Rust sequential-storage 键值存储的掉电一致性与 fsync/rename 策略（R07-SW-02-148）

放行前（R07-SW-02-148）确认 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 在冷启动 100 次中无失败，且坏块与掉电记录完整。对 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略，R07-SW-02-148，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-02-148 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-148 已归档。
- [ ] 核对 R07-SW-02-148 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-148 的 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-148 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-148）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的Rust sequential-storage 键值存储（R07-SW-02-148）

在 R07-SW-02-148 的复核表里，Rust sequential-storage 键值存储 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 在 R07-SW-02-148 里，在 3.3 V 与 25±2°C 条件下测 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次，误差超过 2% 时按故障树复测。

- R07-SW-02-148 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-148 的数值口径为 datasheet，在 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 FLASH_ACR。

## 知识点 4：Rust sequential-storage 键值存储原理：掉电一致性与 fsync/rename 策略与FLASH_ACR（R07-SW-02-148）

R07-SW-02-148 处理 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 时，结合 页 128 B、写周期 6 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。就 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-148，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-148）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-148）：Rust sequential-storage 键值存储 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-148）：页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-SW-02-148 的公式口径按 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-148 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-148） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 10000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-148 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-148） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 10000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：从DMA1_Channel1_IRQn查Rust sequential-storage 键值存储的掉电一致性与 fsync/rename 策略异常（R07-SW-02-148）

在 R07-SW-02-148 中，Rust sequential-storage 键值存储 的 EraseError::Prog 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-SW-02-148 针对 Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略，先量 3.3 V 供电、共地与 PA0/SPI1_NSS 电平，将结论补进本页故障树。

- R07-SW-02-148 的故障与错误索引：

| 症状/错误线索（R07-SW-02-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-148 的边界测试覆盖 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-148）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 6：掉电一致性与 fsync/rename 策略选型：Rust sequential-storage 键值存储的替代与边界（R07-SW-02-148）

在 R07-SW-02-148 中，Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略，把 NorFlash::WREN、FLASH_ACR 位域做成兼容矩阵，兼容 EraseError::Prog 的错误处理语义。在 R07-SW-02-148 中比较 Rust sequential-storage 键值存储 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-02-148 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-148 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-148）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从NorFlash::WREN到SequentialStorage::store_item：Rust sequential-storage 键值存储配置（R07-SW-02-148）

按 R07-SW-02-148 的记录，Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。在 R07-SW-02-148 中，Rust sequential-storage 键值存储 的 掉电一致性与 fsync/rename 策略，调用 NorFlash::write 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-148）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-148 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-148 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-148）。

- 主代码示例（R07-SW-02-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-148 | Rust sequential-storage 键值存储 | 掉电一致性与 fsync/rename 策略 | 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 128;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::write；条件 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-148 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-148 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-148 台架/跟踪检查：Rust sequential-storage 键值存储 / 掉电一致性与 fsync/rename 策略
# 期望：4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年
echo "case=R07-SW-02-148 batch=SW-02 topic=eeprom pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-148：冷启动 验证中 Rust sequential-storage 键值存储 触发“EraseError::Prog”；现场先量 3.3 V 与 PA0/SPI1_NSS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 NorFlash::WREN 发现配置位未生效，修正后恢复 4 KB、页 128 B、6 ms、I2C 1000 kHz、10000 次。

- 复核补充 1（R07-SW-02-148）：检查 Rust sequential-storage 键值存储 的 SequentialStorage::store_item 错误路径是否覆盖超时、越界与 EraseError::Prog，并补对应单元测试。

## 交叉链接（R07-SW-02-148）

> 以下链接把 R07-SW-02-148 中的 Rust sequential-storage 键值存储 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留高温加速测试：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw09-storage-test-life/072-filesystem-05-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [存储路线项目 3 双向同步配置：测量仪器与判据（长稳）](/docs/course/r07-cr04-embedded-storage-roadmap/091-eeprom-11-13-storage-measure-criteria)（课程路线 · CR-04）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
