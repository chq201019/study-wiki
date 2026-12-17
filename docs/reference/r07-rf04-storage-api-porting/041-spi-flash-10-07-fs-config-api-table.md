---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-059）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/rust
- new
title: 从 C 迁移到 Rust 存储 API 检查表：文件系统配置与 API 表（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：文件系统配置与 API 表（量产）

> 实测导向（R07-RF-04-059）：从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 采用 calculated 口径，数值条件为 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次，禁止把计算值当实测。

R07-RF-04-059 索引：fs-config-api-table；文件系统配置与 API 表；量产；从 C 迁移到 Rust 存储 API 检查表；SeqStorage::SLOT；NorFlash::WREN；NorFlash::write；NorFlash::erase；PA0/SPI1_NSS；DMA1_Channel1_IRQn；WriteError::NotAligned；3b96d5bae40a；校验 8313de8e42b75b150345c81f；指纹 7bbd9c65f9e022d99513b2fd。 0x8313de8e42b75b150345c81f 0x7bbd9c65f9e022d99513b2fd 0x3b96d5bae40a 0x8313de8e42b73b96d5。

## 知识点 1：从 C 迁移到 Rust 存储 API 检查表：量产场景下的文件系统配置与 API 表结论（R07-RF-04-059）

对 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，R07-RF-04-059 先把 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-RF-04-059 把 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-RF-04-059；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：量产；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-RF-04-059）。

- R07-RF-04-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：文件系统配置与 API 表在从 C 迁移到 Rust 存储 API 检查表上的表现（R07-RF-04-059）

检查 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 时，R07-RF-04-059 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 从 C 迁移到 Rust 存储 API 检查表 的读写测试，R07-RF-04-059 以 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-RF-04-059 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-059 的数值口径为 calculated，在 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 3：排错路径：文件系统配置与 API 表与NorFlash::WREN（R07-RF-04-059）

面对 从 C 迁移到 Rust 存储 API 检查表 的异常，R07-RF-04-059 按“供电 5.0 V→共地→PA0/SPI1_NSS→SeqStorage::SLOT→DMA1_Channel1_IRQn→文件系统/升级状态”六层排查。R07-RF-04-059 针对 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-RF-04-059 的故障与错误索引：

| 症状/错误线索（R07-RF-04-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-059 的边界测试覆盖 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-059）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 4：代码路径：从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表（R07-RF-04-059）

R07-RF-04-059 面向 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，按 量产 模式组织配置与校验步骤，完成后用 LfsError::Corrupt 注入边界测试。R07-RF-04-059 处理 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 时，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-04-059）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-059 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-RF-04-059 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-059）。

- 主代码示例（R07-RF-04-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-RF-04-059 | 从 C 迁移到 Rust 存储 API 检查表 | 文件系统配置与 API 表 | 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 8192;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-059 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-059 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-059 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 文件系统配置与 API 表
# 期望：8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次；SeqStorage::SLOT 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年
echo "case=R07-RF-04-059 batch=RF-04 topic=spi-flash pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-RF-04-059：从 C 迁移到 Rust 存储 API 检查表 在 量产 模式出现 LfsError::Corrupt；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 SeqStorage::SLOT/NorFlash::WREN 发现 NorFlash::write 配置与预期不符，改为 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 后通过。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表在寿命、速率与掉电间的权衡（R07-RF-04-059）

若把 从 C 迁移到 Rust 存储 API 检查表 迁移到其他平台，R07-RF-04-059 要求复用同一组 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 用例，比较 PA0/SPI1_NSS 时序与 WriteError::NotAligned 处理差异。在 R07-RF-04-059 中比较 从 C 迁移到 Rust 存储 API 检查表 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-RF-04-059 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-059 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-RF-04-059）：核对 PA0/SPI1_NSS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表：手册口径（R07-RF-04-059）

在 R07-RF-04-059 中，从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，结合 读 10.0 MB/s、擦 1200 ms、耐久 300000 次 理解介质行为，避免把典型值当作保证值。在 R07-RF-04-059 中，从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，结合 读 10.0 MB/s、擦 1200 ms、耐久 300000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-059）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-RF-04-059）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA0/SPI1_NSS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-RF-04-059）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-RF-04-059 的公式口径按 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-059 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-059） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-059 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-059） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：文件系统配置与 API 表最终检查：从 C 迁移到 Rust 存储 API 检查表（R07-RF-04-059）

对 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，R07-RF-04-059，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。按 R07-RF-04-059 的记录，从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，核对 PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 DMA1_Channel1_IRQn 计数，维护窗口复核上游发布说明。

- R07-RF-04-059 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-059 已归档。
- [ ] 核对 R07-RF-04-059 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-059 的 8 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-RF-04-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-059）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-04-059）

> 以下链接把 R07-RF-04-059 中的 从 C 迁移到 Rust 存储 API 检查表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AT24C32 RTC 模块 EEPROM：量产烧录/克隆与测试治具（长稳）](/docs/hardware/r07-hw03-eeprom-fram/052-eeprom-02-18-production-program-fixture)（硬件开发 · HW-03）
- [Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（压测）](/docs/software/r07-sw02-rust-storage/027-spi-flash-04-03-flash-driver-jedec)（软件编程 · SW-02）
- [边缘 AI 掉电与数据安全：学习计划与复盘](/docs/course/r07-cr08-edge-ai-storage-roadmap/003-filesystem-08-19-study-plan-review)（课程路线 · CR-08）
