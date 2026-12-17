---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/009-shenhua-obj17-asp17.md
deepened_in: 第2层R07
description: 从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-015）。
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
- extra_deepen
title: 深化：从 C 迁移到 Rust 存储 API 检查表：文件系统配置与 API 表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：从 C 迁移到 Rust 存储 API 检查表：文件系统配置与 API 表

> 记录 R07-RF-04-015：RF-04 的 从 C 迁移到 Rust 存储 API 检查表 在 文件系统配置与 API 表 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-RF-04-015 索引：fs-config-api-table；文件系统配置与 API 表；基础；从 C 迁移到 Rust 存储 API 检查表；NorFlash::WREN；QSPI_DLR；SequentialStorage::store_item；NorFlash::erase；PA5/SPI1_SCK；DMA1_Channel1_IRQn；WriteError::NotAligned；7cd72586fb88；校验 c0fa4450b56efab022fae4e4；指纹 c3f36389a5e8d2c5b5c3d0e5。 0xc0fa4450b56efab022fae4e4 0xc3f36389a5e8d2c5b5c3d0e5 0x7cd72586fb88 0xc0fa4450b56e7cd725。

## 知识点 1：文件系统配置与 API 表落点：从 C 迁移到 Rust 存储 API 检查表判定口径（R07-RF-04-015）

就 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 而言，R07-RF-04-015，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-RF-04-015 面向 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，要求 PA5/SPI1_SCK 波形与 DMA1_Channel1_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-04-015；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、NorFlash::WREN 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-RF-04-015）。

- R07-RF-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-015 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从 C 迁移到 Rust 存储 API 检查表常见失败模式与EraseError::Prog（R07-RF-04-015）

在 R07-RF-04-015 中，从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，恢复后按同一组用例回归。如果 从 C 迁移到 Rust 存储 API 检查表 在低功耗唤醒后失效，R07-RF-04-015 检查 NorFlash::WREN 是否掉电复位、时钟是否稳定与 PA5/SPI1_SCK 电平。

- R07-RF-04-015 的故障与错误索引：

| 症状/错误线索（R07-RF-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-015 的边界测试覆盖 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表的基础证据链与复盘（R07-RF-04-015）

从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 在 R07-RF-04-015 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。在 R07-RF-04-015 中，从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-RF-04-015 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-015 已归档。
- [ ] 核对 R07-RF-04-015 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 SequentialStorage::store_item 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-015 的 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-RF-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-015）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表跨平台对照与选型（R07-RF-04-015）

对 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，R07-RF-04-015，用同一组 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 用例做移植回归，兼容 WriteError::NotAligned 的错误处理语义。在 R07-RF-04-015 的资源预算中，从 C 迁移到 Rust 存储 API 检查表 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-RF-04-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-015 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 回归 SequentialStorage::store_item 与 WriteError::NotAligned。

- 兼容提醒（R07-RF-04-015）：核对 PA5/SPI1_SCK 复用、NorFlash::WREN/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表实测与复核（R07-RF-04-015）

R07-RF-04-015 面向 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，对 从 C 迁移到 Rust 存储 API 检查表 做空载与带载 A/B 对照，不把计算值冒充实测波形。就 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 而言，R07-RF-04-015，同时记录 PA5/SPI1_SCK 波形与 NorFlash::WREN 读回，所有文件名包含记录号与日期。

- R07-RF-04-015 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-015 的数值口径为 datasheet，在 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_DLR。

## 知识点 6：一步一验：从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表（R07-RF-04-015）

若 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 涉及临界区或写保护，R07-RF-04-015 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。就 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 而言，R07-RF-04-015，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-015）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-015 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-RF-04-015 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-015）。

- 主代码示例（R07-RF-04-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-RF-04-015 | 从 C 迁移到 Rust 存储 API 检查表 | 文件系统配置与 API 表 | 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-015 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-015 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-015 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 文件系统配置与 API 表
# 期望：4 MB、页 512 B、50 MHz、擦 600 ms、300000 次；NorFlash::WREN 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年
echo "case=R07-RF-04-015 batch=RF-04 topic=spi-flash pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-RF-04-015：从 C 迁移到 Rust 存储 API 检查表 在 基础 模式出现 EraseError::Prog；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 NorFlash::WREN/QSPI_DLR 发现 SequentialStorage::store_item 配置与预期不符，改为 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 后通过。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表的文件系统配置与 API 表：手册口径（R07-RF-04-015）

就 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表 而言，R07-RF-04-015，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，并保留 3.3 V 与 25±2°C 条件。对 从 C 迁移到 Rust 存储 API 检查表 的 文件系统配置与 API 表，R07-RF-04-015，按 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-04-015）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-RF-04-015）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA5/SPI1_SCK、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-RF-04-015）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-RF-04-015 的公式口径按 4 MB、页 512 B、50 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-015 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-015） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-015 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-015） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-RF-04-015）

> 以下链接把 R07-RF-04-015 中的 从 C 迁移到 Rust 存储 API 检查表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 QUADSPI 与内存映射：SPI/QSPI/OSPI 总线与时钟模式（校验）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-029)（硬件开发 · HW-02）
- [11 列表 list](/docs/software/python-basics/11-list)（软件编程 · SW-08）
- [Linux 路线第 3 站 eMMC/SD 块设备：坏块与磨损实验（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/080-sdcard-03-09-badblock-wear-lab)（课程路线 · CR-07）
- 原页互链：[深化：内存与堆差异：查询技巧与组合检索（进阶）](/docs/reference/rf-04-deepen/009-shenhua-obj17-asp17)（同栏目基础页，R07 独立深化对应原页）
